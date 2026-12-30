"""Camera lens, 8 elements, 7.681 mm, f/1.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.38  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    6: (8.1312, -0.00057574, -2.1811e-05, 6.0811e-07, -6.8337e-08, 1.9317e-09, -4.2359e-11, 2.4349e-13, 1.3872e-14, -1.9386e-15),
    7: (0.1829, 0.00010531, -1.1082e-05, 2.97e-07, -2.7739e-08, 8.6712e-10, -7.8225e-12, -3.3555e-13, -1.1628e-14, 3.3478e-16),
    12: (34.105, 0.0005629, -3.9872e-06, -2.4854e-07, 1.4357e-08, 1.8238e-10, -4.5014e-12, -3.8498e-13, -6.2337e-15, 5.7074e-16),
    13: (-90.058, 0.00071455, -2.9737e-06, 1.3028e-07, 4.2945e-09, 1.1381e-10, -5.0029e-12, -2.0664e-13, -1.6728e-16, 4.7221e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -12.022, None),  # 1
    (-94.999, 0.631, 1.5891),
    (6.523, 2.24, None),
    (29.728, 1.89, 1.7552),
    (145.061, 7.056, None),  # 5
    (15.372, 2.675, 1.6192),
    (-10.519, 0.2, None),
    (57.054, 5.252, 1.497),
    (-8.393, 0.05, None),
    (-11.409, 0.25, 1.7618),  # 10
    (18.613, 0.165, None),
    (35.218, 1.315, 1.8513),
    (-60.657, 1.05, None),
    (16.289, 6.796, 1.734),
    (23.402, 2.386, None),  # 15
    (-6.045, 0.81, 1.8467),
    (-8.347, 0.2, None),
    (INF, 0.9, 1.5168),
    (INF, 0.2, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12724242B2/table-5")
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
