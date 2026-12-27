"""US12405456B2/example-1: zoom lens, 25 elements, 24.72 to 101.86 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, d9, d16, d25, d35, d37, d39, d44
    1: (24.72, 2.9, 0.8, 41.01, 19.68, 2.8, 7.64, 6.39, 11.98),
    2: (50.19, 2.9, 16.04, 21.11, 9.87, 1.19, 6.92, 8.72, 26.45),
    3: (101.86, 2.9, 34.02, 2.98, 0.79, 1.18, 6.23, 23.36, 21.74),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, 3.79285e-06, -1.22591e-10, 5.4676e-13, 0.0),
    33: (0.0, -7.34648e-06, -3.52185e-09, 3.20919e-13, 0.0),
    38: (0.0, 1.44392e-06, 4.53989e-09, -1.13675e-13, -4.07591e-15),
}  # fmt: skip


def rows(d9, d16, d25, d35, d37, d39, d44):
    """Surfaces 1 to 44: radius, thickness, (index, Abbe number)."""
    return [
        (-207.425, 1.7, (1.83481, 42.7)),  # 1
        (95.825, 4.21, None),
        (393.916, 2.0, (1.72047, 34.7)),
        (105.832, 8.46, (1.59522, 67.7)),
        (-203.044, 0.15, None),  # 5
        (124.562, 5.68, (1.72916, 54.7)),
        (-487.042, 0.15, None),
        (78.249, 6.74, (1.72916, 54.7)),
        (-444.181, d9, None),
        (8601.52, 1.2, (1.804, 46.5)),  # 10
        (28.416, 5.54, None),
        (-738.337, 1.0, (1.497, 81.5)),
        (63.533, 3.06, None),
        (-115.61, 1.0, (1.497, 81.5)),
        (35.816, 3.84, (1.90366, 31.3)),  # 15
        (169.674, d16, None),
        (INF, 1.0, None),  # 17: stop
        (67.476, 3.22, (1.84666, 23.8)),
        (-1153.421, 0.6, None),
        (55.893, 1.2, (2.001, 29.1)),  # 20
        (34.548, 6.77, (1.51742, 52.4)),
        (-82.213, 3.04, None),
        (-43.69, 0.05, (1.59022, 30.1)),
        (-46.141, 1.2, (1.72916, 54.7)),
        (4358.607, d25, None),  # 25
        (172.999, 7.58, (1.497, 81.5)),
        (-27.25, 1.19, (1.834, 37.2)),
        (231.097, 0.15, None),
        (48.103, 7.69, (1.48749, 70.2)),
        (-81.882, 0.15, None),  # 30
        (42.435, 9.37, (1.43875, 94.7)),
        (-82.878, 0.15, None),
        (78.425, 2.4, (1.854, 40.4)),
        (37.2, 9.41, (1.618, 63.4)),
        (-70.814, d35, None),  # 35
        (161.341, 1.2, (1.7725, 49.6)),
        (28.989, d37, None),
        (48.348, 3.91, (1.58313, 59.4)),
        (95.15, d39, None),
        (224.141, 7.07, (1.8081, 22.8)),  # 40
        (-35.894, 1.5, (1.497, 81.5)),
        (361.709, 7.03, None),
        (-34.951, 1.5, (1.92286, 20.9)),
        (-125.011, d44, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12405456B2/example-1")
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
