"""Miniature camera lens, 3 elements, 4 mm, f/1.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    3: (14.9, -0.10045, 0.80964, -12.699, 114.83, -679.22, 2771.7, -8046.6, 16890.0, -25713.0, 28108.0, -21481.0, 10883.0, -3280.0, 444.0),
    4: (-2.6545, -0.68164, 2.8433, -8.6631, 17.87, -22.736, 10.333, 20.897, -50.794, 56.729, -39.476, 17.933, -5.1882, 0.87, -0.0644),
    5: (-30.193, -1.0901, 3.1909, -7.0179, 11.44, -13.683, 12.049, -7.8215, 3.7271, -1.2867, 0.31343, -0.051287, 0.0051285, -0.000252, 2.54e-06),
    6: (-9.1851, -0.34749, 0.6834, -1.0587, 1.2679, -1.1838, 0.87583, -0.51442, 0.23615, -0.082458, 0.021167, -0.0038268, 0.00045752, -3.23e-05, 1.01e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.442, 1.776, 1.713),  # 1
    (5.319, 0.82, None),
    (-4.639, 1.303, 1.6613),
    (-1.508, 0.14, None),
    (2.138, 0.348, 1.6613),  # 5
    (1.072, 0.752, None),
    (INF, 0.3, 1.5168),
    (INF, 0.05, None),
    (INF, 0.4, 1.5168),
    (INF, 0.045, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12838419B2/table-17")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
