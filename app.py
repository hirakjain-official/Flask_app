import os
from flask import Flask, render_template, request, redirect, url_for, flash
from pipe_optimizer import find_best_combinations

app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "dev-secret-key")

@app.route('/')
def index():
    """Main page with input form"""
    return render_template('index.html')

@app.route('/custom')
def custom():
    """Custom sizes input page"""
    return render_template('custom.html')

@app.route('/optimize', methods=['POST'])
def optimize():
    """Process the optimization request and show results"""
    try:
        # Get form data
        stock_length = int(request.form.get('stock_length', 0))
        top_n = int(request.form.get('top_n', 10))
        
        # Validate inputs
        if stock_length <= 0:
            flash('Stock length must be a positive number', 'error')
            return redirect(url_for('index'))
        
        if top_n <= 0:
            flash('Number of combinations must be a positive number', 'error')
            return redirect(url_for('index'))
        
        # Predefined sizes as per the original code
        sizes = [2000, 2500, 3000, 1440, 1140, 940]
        
        # Run optimization
        results = find_best_combinations(stock_length, sizes, top_n)
        
        # Prepare results for display
        formatted_results = []
        for i, (waste, pieces, counts) in enumerate(results, start=1):
            combo = [f"{cnt}×{sz}mm" for cnt, sz in zip(counts, sizes) if cnt > 0]
            formatted_results.append({
                'rank': i,
                'combinations': ', '.join(combo),
                'pieces': pieces,
                'used': stock_length - waste,
                'waste': waste
            })
        
        return render_template('results.html', 
                             results=formatted_results, 
                             stock_length=stock_length,
                             top_n=top_n)
        
    except ValueError:
        flash('Please enter valid numbers for both fields', 'error')
        return redirect(url_for('index'))
    except Exception as e:
        flash(f'An error occurred: {str(e)}', 'error')
        return redirect(url_for('index'))

@app.route('/optimize_custom', methods=['POST'])
def optimize_custom():
    """Process the custom sizes optimization request and show results"""
    try:
        # Get form data
        stock_length = int(request.form.get('stock_length', 0))
        num_sizes = int(request.form.get('num_sizes', 0))
        top_n = int(request.form.get('top_n', 10))
        
        # Validate inputs
        if stock_length <= 0:
            flash('Stock length must be a positive number', 'error')
            return redirect(url_for('custom'))
        
        if num_sizes <= 0 or num_sizes > 10:
            flash('Number of sizes must be between 1 and 10', 'error')
            return redirect(url_for('custom'))
        
        if top_n <= 0:
            flash('Number of combinations must be a positive number', 'error')
            return redirect(url_for('custom'))
        
        # Get custom sizes from form
        sizes = []
        for i in range(1, num_sizes + 1):
            size = int(request.form.get(f'size_{i}', 0))
            if size <= 0:
                flash(f'Size {i} must be a positive number', 'error')
                return redirect(url_for('custom'))
            if size > stock_length:
                flash(f'Size {i} ({size}mm) cannot be larger than stock length ({stock_length}mm)', 'error')
                return redirect(url_for('custom'))
            sizes.append(size)
        
        # Run optimization
        results = find_best_combinations(stock_length, sizes, top_n)
        
        # Prepare results for display
        formatted_results = []
        for i, (waste, pieces, counts) in enumerate(results, start=1):
            combo = [f"{cnt}×{sz}mm" for cnt, sz in zip(counts, sizes) if cnt > 0]
            formatted_results.append({
                'rank': i,
                'combinations': ', '.join(combo),
                'pieces': pieces,
                'used': stock_length - waste,
                'waste': waste
            })
        
        return render_template('results.html', 
                             results=formatted_results, 
                             stock_length=stock_length,
                             top_n=top_n,
                             custom_sizes=sizes)
        
    except ValueError:
        flash('Please enter valid numbers for all fields', 'error')
        return redirect(url_for('custom'))
    except Exception as e:
        flash(f'An error occurred: {str(e)}', 'error')
        return redirect(url_for('custom'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
