import numpy as np

def calculate_angle(a, b, c):
    """
    Calculates the angle at point 'b' formed by the line segments 'ab' and 'bc'.

    This function uses the arctangent of the y and x differences of the vectors
    (a-b) and (c-b). Using numpy.arctan2 handles the correct quadrant for the
    angles formed by the vectors with the x-axis.

    Math explanation:
    1. Find the absolute angle of line 'ab' relative to the x-axis: arctan2(y_a - y_b, x_a - x_b)
    2. Find the absolute angle of line 'cb' relative to the x-axis: arctan2(y_c - y_b, x_c - x_b)
    3. Subtract the two angles to find the difference.
    4. Convert from radians to degrees.
    5. Ensure the result is positive and <= 180 degrees (the interior angle).

    Args:
        a (tuple/list): Coordinates of the first point [x, y], e.g., the hip.
        b (tuple/list): Coordinates of the vertex point [x, y], e.g., the knee.
        c (tuple/list): Coordinates of the third point [x, y], e.g., the ankle.

    Returns:
        float: The angle at the vertex 'b' in degrees, between 0.0 and 180.0.
    """
    a = np.array(a)
    b = np.array(b)
    c = np.array(c)

    # Calculate absolute angles in radians
    # Note: we use (point[1] - b[1], point[0] - b[0]) which is (y, x)
    radians = np.arctan2(c[1] - b[1], c[0] - b[0]) - np.arctan2(a[1] - b[1], a[0] - b[0])
    
    # Convert to degrees
    angle = np.abs(radians * 180.0 / np.pi)

    # Ensure angle is between 0 and 180
    if angle > 180.0:
        angle = 360.0 - angle

    return angle
