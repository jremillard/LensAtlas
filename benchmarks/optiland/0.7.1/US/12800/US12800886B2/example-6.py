"""US12800886B2/example-6: zoom lens, 27 elements, 4.26 to 65.32 mm, f/1.87 to 3.05. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 34

POSITIONS = {  # focal length, F-number, half field, d21, d30, d33, d39
    1: (4.26, 1.87, 52.22, 0.47, 39.91, 14.99, 45.53),
    2: (15.5, 1.86, 19.53, 36.42, 5.86, 17.75, 40.87),
    3: (65.32, 3.05, 4.81, 53.16, 3.67, 2.07, 42.01),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (0.0, 8.54799e-06, 6.48442e-06, -1.41802e-07, 2.19226e-09, -4.53639e-11, 6.50797e-12, -1.1062e-12, 8.9233e-14, -4.05612e-15, 1.1124e-16, -1.83948e-18, 1.7707e-20, -9.72378e-23, 3.15292e-25),
    3: (0.0, -8.90697e-07, -3.35608e-06, 3.7974e-07, -7.00472e-08, 9.30814e-09, -7.37142e-10, 3.1163e-11, -3.24129e-13, -3.28771e-14, 1.58966e-15, -1.76087e-17, -6.55545e-19, 2.2372e-20, -2.036e-22),
    10: (0.0, 3.31773e-07, 1.29716e-06, -5.38599e-08, 1.84566e-08, -2.96537e-09, 2.8134e-10, -1.45178e-11, 2.05135e-13, 1.68411e-14, -7.68327e-16, -4.57121e-18, 1.04059e-18, -2.62172e-20, 2.18082e-22),
    35: (6.60773, 0.0, -4.74213e-06, 0.0, -9.99912e-11, 0.0, -7.56379e-12, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d21, d30, d33, d39):
    """Surfaces 1 to 52: radius, thickness, (index, Abbe number)."""
    return [
        (-651.846, 2.5, (1.83481, 42.7)),  # 1
        (29.886, 17.96, None),
        (205.029, 2.0, (1.83481, 42.7)),
        (133.762, 8.37, None),
        (-93.844, 1.8, (1.83481, 42.7)),  # 5
        (-529.04, 0.15, None),
        (94.3, 3.7, (1.92286, 18.9)),
        (254.951, 1.67, None),
        (137.316, 7.43, (1.603, 65.4)),
        (-129.387, 4.41, None),  # 10
        (-3986.72, 6.22, (1.43387, 95.1)),
        (-72.185, 0.3, None),
        (-68.763, 1.7, (1.8, 29.8)),
        (-129.11, 0.18, None),
        (177.001, 1.7, (1.9165, 31.6)),  # 15
        (53.973, 15.73, (1.43875, 94.7)),
        (-72.95, 0.4, None),
        (145.677, 9.06, (1.43387, 95.1)),
        (-98.739, 0.4, None),
        (198.764, 6.83, (1.76385, 48.5)),  # 20
        (-143.417, d21, None),
        (109.025, 0.7, (2.001, 29.1)),
        (17.638, 3.22, None),
        (-147.134, 0.7, (1.43875, 94.7)),
        (52.607, 2.33, None),  # 25
        (-222.929, 5.23, (1.85478, 24.8)),
        (-13.213, 0.7, (1.883, 40.8)),
        (124.147, 0.21, None),
        (32.929, 2.64, (1.64769, 33.8)),
        (640.048, d30, None),  # 30
        (-29.435, 0.8, (1.72916, 54.7)),
        (42.341, 2.57, (1.84666, 23.8)),
        (558.323, d33, None),
        (INF, 1.2, None),  # 34: stop
        (66.693, 6.4, (1.59522, 67.7)),  # 35
        (-55.306, 0.2, None),
        (129.439, 6.58, (1.53172, 48.8)),
        (-31.398, 1.0, (1.883, 40.8)),
        (-87.887, d39, None),
        (65.836, 5.42, (1.6398, 34.5)),  # 40
        (-55.379, 3.39, None),
        (-71.478, 0.9, (1.883, 40.8)),
        (30.858, 5.07, (1.48749, 70.2)),
        (-107.443, 0.2, None),
        (51.336, 7.84, (1.43875, 94.7)),  # 45
        (-21.995, 0.9, (2.001, 29.1)),
        (-59.375, 0.13, None),
        (92.546, 5.49, (1.48749, 70.2)),
        (-34.223, 3.27, None),
        (INF, 33.0, (1.60859, 46.4)),  # 50
        (INF, 13.2, (1.5168, 64.2)),
        (INF, 6.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12800886B2/example-6")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
