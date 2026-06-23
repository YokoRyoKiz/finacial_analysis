import json

def calculate_financials(data):
    results = {}
    for company, years in data.items():
        results[company] = {}
        for year, values in years.items():
            if year == 'per':
                continue
            sales = values['sales']
            gross_profit = values['gross_profit']
            op_profit = values['op_profit']
            eps = values['eps']
            
            # Assumptions based on typical Japanese financial analysis
            # Variable Costs = Cost of Sales = Sales - Gross Profit
            variable_costs = sales - gross_profit
            # Fixed Costs = SG&A = Gross Profit - Operating Profit
            fixed_costs = gross_profit - op_profit
            
            # Marginal Profit = Gross Profit
            marginal_profit_ratio = gross_profit / sales
            
            # Break-Even Point Sales
            bep = fixed_costs / marginal_profit_ratio
            
            results[company][year] = {
                'variable_costs': variable_costs,
                'fixed_costs': fixed_costs,
                'bep': bep,
                'eps': eps,
                'sales': sales
            }
        
        # 2029 Forecast
        # Calculate CAGR of Sales and EPS from 2021 to 2023 (2 years)
        sales_2021 = years['2021']['sales']
        sales_2023 = years['2023']['sales']
        eps_2021 = years['2021']['eps']
        eps_2023 = years['2023']['eps']
        
        sales_cagr = (sales_2023 / sales_2021) ** (1/2) - 1
        eps_cagr = (eps_2023 / eps_2021) ** (1/2) - 1
        
        # Predict 2029 (6 years from 2023)
        sales_2029 = sales_2023 * ((1 + sales_cagr) ** 6)
        eps_2029 = eps_2023 * ((1 + eps_cagr) ** 6)
        
        per = data[company]['per']
        stock_price_2029 = eps_2029 * per
        
        results[company]['forecast_2029'] = {
            'sales_cagr': sales_cagr,
            'eps_cagr': eps_cagr,
            'sales_2029': sales_2029,
            'eps_2029': eps_2029,
            'stock_price_2029': stock_price_2029
        }
        
    return results

if __name__ == "__main__":
    data = {
        "Calbee": {
            "per": 24.06,
            "2021": {"sales": 266732, "gross_profit": 117800, "op_profit": 26170, "eps": 136.25},
            "2022": {"sales": 245419, "gross_profit": 84000, "op_profit": 25135, "eps": 115.16},
            "2023": {"sales": 279315, "gross_profit": 90200, "op_profit": 22233, "eps": 159.22}
        },
        "Meiji Holdings": {
            "per": 13.0,
            "2021": {"sales": 1013092, "gross_profit": 323283, "op_profit": 92922, "eps": 226.26},
            "2022": {"sales": 1062157, "gross_profit": 323375, "op_profit": 75433, "eps": 303.62},
            "2023": {"sales": 1105494, "gross_profit": 306478, "op_profit": 84322, "eps": 247.39}
        }
    }
    
    res = calculate_financials(data)
    with open('financial_results.json', 'w', encoding='utf-8') as f:
        json.dump(res, f, ensure_ascii=False, indent=2)
    print("Calculations complete. Results saved to financial_results.json")
