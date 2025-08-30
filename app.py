import os
from flask import Flask, render_template, request, redirect, url_for, flash
from pipe_optimizer import find_best_combinations

app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "dev-secret-key")

@app.route('/')
def index():
    """Main page with input form"""
    return render_template('index.html')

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

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
