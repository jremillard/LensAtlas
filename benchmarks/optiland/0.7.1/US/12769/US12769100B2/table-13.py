"""US12769100B2/table-13: zoom lens, 19 elements, 51.518 to 582.185 mm, f/4.6 to 8.2. Optiland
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

POSITIONS = {  # focal length, F-number, d5, d12, d21, d26, d28, d31, d33
    1: (51.518, 4.6, 1.0, 35.638, 19.388, 23.346, 6.257, 3.916, 13.488),
    2: (173.153, 6.5, 55.62, 23.564, 2.835, 14.002, 15.601, 6.835, 28.691),
    3: (582.185, 8.2, 82.334, 1.5, 6.054, 0.997, 28.606, 1.0, 62.564),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (0.0, -2.85421e-06, 2.61263e-08, -7.89966e-11, -2.15051e-12, 2.4809e-14),
    23: (0.0, 8.93951e-06, 4.07104e-08, -6.18707e-10, 3.43819e-12, 4.07348e-15),
}  # fmt: skip


def rows(d5, d12, d21, d26, d28, d31, d33):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (161.851, 1.2, (1.8707, 40.73)),  # 1
        (74.926, 10.737, (1.437, 95.1)),
        (-976.687, 0.2, None),
        (75.504, 10.535, (1.497, 81.61)),
        (-1427.877, d5, None),  # 5
        (60.35, 3.937, (1.84666, 23.78)),
        (-75.869, 0.8, (1.59282, 68.62)),
        (48.223, 5.494, None),
        (-429.392, 0.8, (1.8707, 40.73)),
        (67.831, 2.545, None),  # 10
        (-41.475, 1.0, (1.95375, 32.32)),
        (213.032, d12, None),
        (INF, 1.5, None),  # 13: stop
        (49.394, 2.781, (1.6968, 55.46)),
        (-196.292, 0.2, None),  # 15
        (849.274, 3.536, (1.72825, 28.32)),
        (-26.315, 0.8, (2.001, 29.13)),
        (501.04, 0.5, None),
        (52.271, 0.8, (1.8042, 46.5)),
        (28.82, 4.0, (1.5168, 64.2)),  # 20
        (-270.889, d21, None),
        (29.854, 4.209, (1.61881, 63.85)),
        (-41.616, 0.7, None),
        (-110.467, 0.8, (1.83481, 42.72)),
        (19.923, 4.284, (1.51742, 52.15)),  # 25
        (-65.228, d26, None),
        (70.882, 0.8, (1.72916, 54.67)),
        (28.742, d28, None),
        (-72.596, 0.8, (1.72916, 54.67)),
        (20.652, 4.707, (1.6727, 32.17)),  # 30
        (-37.915, d31, None),
        (-39.396, 0.8, (1.755, 52.32)),
        (-5675.591, d33, None),
        (INF, 2.5, (1.5168, 64.2)),
        (INF, 1.0, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12769100B2/table-13")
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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
