import math

def robust_regression_calc(data_str: str) -> str:
    """
    A tool to calculate the slope of a linear trend using a simplified Robust approach.
    Input should be a string of comma-separated numbers (e.g., "1,2,3,4,100").
    This simulates handling outliers in data (like in Mathematical Modeling).
    """
    try:
        data = [float(x) for x in data_str.split(',')]
        if len(data) < 2:
            return "Error: Need at least 2 data points."
        
        # Simplified logic: Remove max/min if they deviate too much (Outlier removal)
        mean_val = sum(data) / len(data)
        filtered_data = [x for x in data if abs(x - mean_val) < 2 * (sum(abs(i - mean_val) for i in data) / len(data))]
        
        # Simple linear slope calculation (Least Squares)
        n = len(filtered_data)
        x = list(range(n))
        sum_x = sum(x)
        sum_y = sum(filtered_data)
        sum_xy = sum(x[i] * filtered_data[i] for i in range(n))
        sum_x2 = sum(i**2 for i in x)
        
        slope = (n * sum_xy - sum_x * sum_y) / (n * sum_x2 - sum_x**2)
        
        return f"Calculated Trend Slope: {slope:.4f} (Outliers removed from original {len(data)} points)"
    except Exception as e:
        return f"Error processing data: {str(e)}"

def get_weather_mock(location: str) -> str:
    """Get the current weather for a location."""
    return f"The weather in {location} is sunny with a temperature of 25°C."

# Tool Registry
TOOLS = {
    "robust_calc": robust_regression_calc,
    "get_weather": get_weather_mock
}

TOOL_DESCRIPTIONS = """
robust_calc(data_str): Calculate the trend slope of a dataset, handling outliers automatically. Input is comma-separated numbers.
get_weather(location): Get the weather for a specific city.
"""