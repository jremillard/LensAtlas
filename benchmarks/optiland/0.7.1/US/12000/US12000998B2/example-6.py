"""Zoom lens, 16 elements, 14.4 to 23.3 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.72  # no value depends on it

POSITIONS = {  # d8, d12, d15, d22, d30
    1: (20.6874, 6.6363, 1.5, 5.7449, 0.5),
    2: (10.5726, 9.9733, 3.6282, 2.4116, 5.5629),
    3: (6.5831, 10.6667, 4.945, 1.2488, 8.4375),
    4: (1.5, 10.4559, 6.2785, 0.0, 13.695),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 5.05392e-06, -4.62096e-09, 4.79306e-12, -2.73669e-15, 8.6672e-19),
    2: (-1.0, 3.76598e-06, 8.88285e-09, -7.50984e-12, -1.78288e-14, -8.3771e-17),
    4: (1.0, 1.41674e-05, 2.34561e-09, 1.37528e-10, -4.20057e-13, 1.0803e-15),
    30: (0.0, 9.98516e-06, 4.68513e-09, 1.00957e-10, -3.98485e-13, 9.8755e-16),
}  # fmt: skip


def rows(d8, d12, d15, d22, d30):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (201.4901, 3.1, 1.5168),  # 1
        (15.2473, 15.4015, None),
        (603.8279, 2.0, 1.795256),
        (42.2007, 8.235, None),
        (-63.7303, 1.7, 1.49782),  # 5
        (37.4616, 0.2008, None),
        (34.7568, 5.6708, 1.883),
        (INF, d8, None),
        (INF, 0.0, None),
        (44.7965, 1.1, 1.963),  # 10
        (20.5527, 4.6, 1.69895),
        (-190.9319, d12, None),
        (49.0558, 1.1, 1.963),
        (29.9609, 5.8, 1.5168),
        (-38.9734, d15, None),  # 15
        (INF, 2.7, None),
        (-51.6576, 1.1, 1.883),
        (-116.3501, 1.3131, None),
        (-38.6822, 1.1, 1.883),
        (25.7541, 3.9, 1.963),  # 20
        (-180.39, 1.2, None),
        (INF, d22, None),
        (31.7152, 8.6, 1.49782),
        (-21.9588, 1.2, 1.83481),
        (-35.9397, 0.2, None),  # 25
        (64.5388, 1.2, 1.90265),
        (23.4943, 10.0, 1.49782),
        (-24.5354, 0.2, None),
        (-29.069, 1.2, 1.860999),
        (-47.9865, d30, None),  # 30
        (INF, 35.2, None),
        (INF, 2.0, 1.5168),
        (INF, 1.0502, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12000998B2/example-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
