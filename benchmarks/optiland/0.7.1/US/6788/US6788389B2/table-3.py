"""Lithography lens for 193 nm, NA 0.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1933  # um
STOP = 30  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 58.02355731  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -1.46009e-07, 5.90179e-12, -2.85131e-16, 2.35015e-20, -2.37508e-24, 1.91471e-28),
    16: (0.0, 2.2941e-08, -2.79417e-13, 1.01711e-17, 5.51466e-22, -5.807e-26, 4.36407e-30),
    22: (0.0, 7.96135e-09, -3.69012e-12, 1.92746e-17, 5.3056e-21, -2.9198e-26, -2.77045e-29),
    26: (0.0, 2.10366e-08, -6.46685e-13, -6.55139e-18, 2.42688e-22, 1.18912e-27, -3.53855e-31),
    40: (0.0, -1.69325e-08, 6.62066e-13, -9.55142e-18, -1.36736e-21, 1.08003e-25, -4.11596e-30),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-16644.993, 14.681, 1.5603261),  # 1
    (200.0, 38.16, None),
    (-97.636, 39.394, 1.5603261),
    (-3498.612, 1.963, None),
    (20854.806, 47.225, 1.5014548),  # 5
    (-189.24, 1.0, None),
    (-1848.127, 33.691, 1.5603261),
    (-335.321, 1.0, None),
    (1292.071, 37.309, 1.5603261),
    (-600.215, 1.331, None),  # 10
    (492.732, 38.73, 1.5603261),
    (-3044.576, 77.326, None),
    (190.0, 48.156, 1.5014548),
    (833.704, 12.324, None),
    (177.093, 34.107, 1.5603261),  # 15
    (525.225, 8.344, None),
    (1357.022, 39.94, 1.5603261),
    (104.862, 40.492, None),
    (-211.803, 13.0, 1.5603261),
    (167.689, 25.248, None),  # 20
    (-172.613, 14.042, 1.5603261),
    (207.257, 6.376, None),
    (377.821, 39.683, 1.5014548),
    (-169.378, 86.157, None),
    (-380.085, 20.0, 1.5603261),  # 25
    (515.903, 7.314, None),
    (504.576, 50.802, 1.5014548),
    (-308.601, 1.0, None),
    (1127.574, 30.958, 1.5603261),
    (-781.573, 19.652, None),  # 30
    (763.98, 52.719, 1.5603261),
    (-331.674, 21.193, None),
    (-211.49, 25.066, 1.5603261),
    (-300.0, 26.763, None),
    (1063.093, 41.88, 1.5603261),  # 35
    (-559.169, 1.0, None),
    (189.378, 50.245, 1.5603261),
    (764.962, 1.0, None),
    (145.835, 35.087, 1.5603261),
    (235.771, 1.0, None),  # 40
    (178.25, 45.678, 1.5014548),
    (406.631, 6.433, None),
    (-5014.697, 43.998, 1.5014548),
    (INF, 10.5, None),  # 44
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6788389B2/table-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
