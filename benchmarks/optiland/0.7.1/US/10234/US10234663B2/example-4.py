"""US10234663B2/example-4: zoom lens, 18 elements, 10.3 to 145.498 mm, f/4.12 to 5.85. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d13, d16, d27, d30
    1: (10.3, 4.12, 39.49758, 2.1, 22.31334, 3.17825, 3.8222, 1.23135, 13.949354),
    2: (59.49985, 5.76, None, 32.37072, 6.07934, 4.10045, 2.9, 12.66515, 25.450764),
    3: (145.49848, 5.85, None, 41.89456, 2.2, 1.8, 5.20045, 16.54997, 28.948731),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (10.0, 2.16452e-05, -6.30268e-08, -2.73814e-09, 5.05766e-11, -2.6189e-13),
    23: (0.0, -2.28843e-05, 8.75761e-07, -2.20702e-08, 4.21746e-10, 0.0),
    27: (0.0, -8.32547e-05, -6.55824e-08, 1.23463e-09, -5.63694e-11, 0.0),
    30: (0.0, 3.80084e-05, -2.56034e-08, 4.99788e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d13, d16, d27, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (128.6583, 1.635, (1.95, 29.37)),  # 1
        (43.3153, 8.5924, (1.49782, 82.57)),
        (-200.5952, 0.1, None),
        (41.6932, 4.9416, (1.816, 46.59)),
        (226.2028, d5, None),  # 5
        (500.0, 1.0, (1.851348, 40.1)),
        (9.4698, 3.7102, None),
        (-51.4849, 1.0, (1.883, 40.66)),
        (32.3052, 0.4591, None),
        (17.6836, 4.3937, (1.80809, 22.74)),  # 10
        (-11.5727, 1.0, (1.90265, 35.72)),
        (68.1728, d12, None),
        (INF, d13, None),  # 13: stop
        (23.9084, 1.0, (1.883, 40.66)),
        (12.054, 3.5286, (1.59319, 67.9)),  # 15
        (-41.2723, d16, None),
        (13.3372, 7.1262, (1.816, 46.59)),
        (23.6925, 1.0, (1.85026, 32.35)),
        (10.6208, 2.0, None),
        (22.6183, 3.2312, (1.5168, 63.88)),  # 20
        (-10.6478, 1.0, (1.85026, 32.35)),
        (-17.8847, 1.5, None),
        (88.9298, 1.0, (1.8061, 40.73)),
        (14.7135, 3.267, None),
        (17.6589, 5.9445, (1.56732, 42.58)),  # 25
        (-8.0, 1.0, (1.851348, 40.1)),
        (-23.1716, d27, None),
        (-86.3077, 1.3257, (1.49782, 82.57)),
        (-40.437, 1.0, (1.83441, 37.28)),
        (-70.0, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10234663B2/example-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
