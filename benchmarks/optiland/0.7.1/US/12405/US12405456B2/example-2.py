"""US12405456B2/example-2: zoom lens, 26 elements, 24.73 to 102.12 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d8, d15, d24, d31, d34, d36, d41, d46
    1: (24.73, 2.9, 0.8, 39.32, 19.57, 4.0, 4.47, 7.75, 1.0, 11.8),
    2: (50.23, 2.9, 15.28, 19.23, 9.93, 1.22, 7.5, 7.49, 1.44, 26.61),
    3: (102.12, 2.9, 30.36, 2.99, 0.78, 2.88, 6.25, 7.08, 12.05, 26.29),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.0, 4.39269e-06, 1.10097e-09, 6.31456e-13, 0.0),
    30: (0.0, -5.80494e-06, -2.08319e-09, -2.99833e-12, 0.0),
    31: (0.0, 1.13763e-06, -3.28114e-09, 0.0, 0.0),
    37: (0.0, 2.38842e-06, -2.70374e-09, -1.84658e-11, 2.89507e-14),
    38: (0.0, 6.75134e-08, -3.59874e-09, -2.39776e-11, 3.36099e-14),
}  # fmt: skip


def rows(d8, d15, d24, d31, d34, d36, d41, d46):
    """Surfaces 1 to 46: radius, thickness, (index, Abbe number)."""
    return [
        (-208.117, 2.0, (2.001, 29.1)),  # 1
        (125.012, 1.73, None),
        (201.666, 6.72, (1.59522, 67.7)),
        (-188.208, 0.13, None),
        (120.22, 5.48, (1.83481, 42.7)),  # 5
        (-1189.696, 0.15, None),
        (69.551, 5.71, (1.83481, 42.7)),
        (436.182, d8, None),
        (214.024, 1.2, (1.90043, 37.4)),
        (26.866, 6.02, None),  # 10
        (-282.246, 1.2, (1.59522, 67.7)),
        (48.782, 4.24, None),
        (-64.715, 1.2, (1.497, 81.5)),
        (39.804, 4.37, (1.85025, 30.1)),
        (-376.767, d15, None),  # 15
        (INF, 1.0, None),  # 16: stop
        (76.845, 3.2, (1.84666, 23.8)),
        (-332.575, 0.5, None),
        (56.009, 0.9, (2.001, 29.1)),
        (34.921, 6.63, (1.51742, 52.4)),  # 20
        (-82.324, 3.17, None),
        (-40.899, 0.05, (1.59022, 30.1)),
        (-43.512, 1.2, (1.72916, 54.7)),
        (-438.046, d24, None),
        (107.656, 9.03, (1.497, 81.5)),  # 25
        (-23.891, 1.19, (1.95375, 32.3)),
        (-1561.807, 0.15, None),
        (57.153, 9.76, (1.43875, 94.7)),
        (-41.965, 0.15, None),
        (84.677, 7.95, (1.804, 46.5)),  # 30
        (-52.89, d31, None),
        (185.555, 2.58, (1.89286, 20.4)),
        (-333.256, 1.2, (1.618, 63.4)),
        (46.156, d34, None),
        (77.039, 1.2, (2.001, 29.1)),  # 35
        (30.744, d36, None),
        (37.408, 4.07, (1.58313, 59.4)),
        (53.618, 0.13, None),
        (47.87, 1.39, (2.00069, 25.5)),
        (25.731, 9.31, (1.618, 63.4)),  # 40
        (176.934, d41, None),
        (54.577, 7.41, (1.84666, 23.8)),
        (-80.249, 1.5, (1.48749, 70.2)),
        (42.16, 7.49, None),
        (-49.214, 1.5, (1.92286, 20.9)),  # 45
        (-97.002, d46, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12405456B2/example-2")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
