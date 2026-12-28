"""US12800886B2/example-5: zoom lens, 28 elements, 10.4 to 40.02 mm, f/2.89 to 3.61. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 30

POSITIONS = {  # focal length, F-number, half field, d19, d26, d29, d35
    1: (10.4, 2.89, 54.91, 1.0, 35.34, 6.01, 17.03),
    2: (18.86, 2.89, 38.12, 27.8, 11.78, 7.29, 12.52),
    3: (40.02, 3.61, 20.3, 52.53, 2.23, 0.99, 3.63),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 7.30634e-06, -7.54574e-09, 8.65243e-12, -4.83724e-15, 2.60356e-19, 1.10034e-21, -3.4551e-25),
    10: (0.0, 1.72912e-06, -5.37259e-10, 1.75411e-13, 0.0, 0.0, 0.0, 0.0),
    20: (0.0, 3.88741e-06, -5.31069e-09, 7.99823e-11, -4.60328e-13, 9.77729e-16, 0.0, 0.0),
    31: (0.0, -1.08698e-05, -8.27919e-10, -1.0383e-11, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d19, d26, d29, d35):
    """Surfaces 1 to 50: radius, thickness, (index, Abbe number)."""
    return [
        (126.921, 2.4, (1.76385, 48.5)),  # 1
        (24.756, 18.01, None),
        (205.334, 1.6, (2.001, 29.1)),
        (31.331, 16.61, None),
        (-28.826, 1.5, (1.883, 40.8)),  # 5
        (-38.396, 3.89, None),
        (362.828, 5.91, (1.89286, 20.4)),
        (-99.897, 4.53, None),
        (79.733, 9.49, (1.618, 63.3)),
        (-98.509, 4.47, None),  # 10
        (462.544, 8.59, (1.497, 81.5)),
        (-52.417, 0.2, None),
        (-51.044, 1.8, (1.76385, 48.5)),
        (-59.895, 0.2, None),
        (-92.715, 1.65, (1.95375, 32.3)),  # 15
        (50.357, 11.35, (1.43875, 94.9)),
        (-52.496, 0.2, None),
        (329.681, 6.39, (1.76385, 48.5)),
        (-86.347, d19, None),
        (463.639, 1.2, (1.90525, 35)),  # 20
        (40.082, 3.64, None),
        (-250.829, 0.8, (1.59522, 67.7)),
        (72.439, 4.04, (1.85478, 24.8)),
        (-64.263, 1.25, None),
        (-33.758, 0.8, (1.76385, 48.5)),  # 25
        (-151.628, d26, None),
        (-62.341, 0.8, (1.603, 65.4)),
        (36.556, 2.38, (1.85478, 24.8)),
        (65.408, d29, None),
        (INF, 3.19, None),  # 30: stop
        (25.857, 8.14, (1.58144, 40.8)),
        (-79.991, 0.2, None),
        (72.746, 6.52, (1.78472, 25.7)),
        (-36.63, 0.9, (2.00069, 25.5)),
        (39.449, d35, None),  # 35
        (793.02, 3.49, (1.56732, 42.8)),
        (-55.886, 0.2, None),
        (44.558, 1.0, (2.0509, 26.9)),
        (28.061, 3.94, (1.53775, 74.7)),
        (84.241, 40.06, None),  # 40
        (48.281, 8.81, (1.552, 70.7)),
        (-60.818, 0.4, None),
        (51.915, 6.05, (1.8081, 22.8)),
        (-84.93, 1.1, (1.883, 40.8)),
        (32.067, 2.44, None),  # 45
        (68.206, 10.3, (1.43875, 94.7)),
        (-20.155, 1.5, (2.0509, 26.9)),
        (-886.515, 3.11, None),
        (76.996, 9.29, (1.48749, 70.2)),
        (-32.448, 37.0, None),  # 50
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12800886B2/example-5")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
