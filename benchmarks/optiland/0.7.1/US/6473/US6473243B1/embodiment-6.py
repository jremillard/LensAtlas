"""Lithography lens with mirrors, 157 nm, NA 0.75, table 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1576  # um
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 168.8638  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 3.27122e-08, -1.25498e-12, 1.61545e-18, 9.57506e-22, 0.0, 0.0),
    3: (0.0, -5.65486e-08, 5.36737e-13, 2.99175e-17, -1.1061e-21, 5.74319e-26, 0.0),
    6: (0.0, 1.01578e-07, -3.89894e-12, 1.30511e-16, 3.97806e-21, -1.68419e-24, 0.0),
    7: (0.0, -4.36213e-08, -9.63479e-12, -3.88721e-16, 2.56221e-20, -8.85379e-24, 0.0),
    10: (0.0, -1.13559e-07, -3.09916e-12, -2.68461e-16, -4.57597e-20, 0.0, 0.0),
    13: (0.0, -1.82574e-07, -1.23744e-11, 2.29903e-15, 1.45553e-19, -1.80396e-23, -2.73373e-27),
    15: (0.0, 5.37993e-07, -3.74964e-11, 1.14e-14, -2.61321e-18, 2.78112e-22, 0.0),
    17: (0.0, -1.04755e-06, 1.86438e-10, -7.77809e-14, -7.29218e-17, 0.0, 0.0),
    20: (0.0, -2.23719e-09, -5.41768e-17, -5.34948e-21, 1.98586e-23, -8.17492e-28, 1.14608e-32),
    22: (0.0, -2.23719e-09, -5.41768e-17, -5.34948e-21, 1.98586e-23, -8.17492e-28, 1.14608e-32),
    26: (0.0, -2.23719e-09, -5.41768e-17, -5.34948e-21, 1.98586e-23, -8.17492e-28, 1.14608e-32),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (412.267, 55.0, 1.56),  # 1
    (278.271, 4.037, None),
    (351.636, 55.0, 1.56),
    (-196.4722, 128.641, None),
    (1852.9256, 55.0, 1.56),  # 5
    (737.1318, 64.319, None),
    (115.3693, 20.0, 1.56),
    (195.0739, 9.315, None),
    (INF, 47.118, None),
    (176.4495, 49.11, 1.56),  # 10
    (471.5455, 87.737, None),
    (962.6665, 52.276, 1.56),
    (-200.4321, 2.246, None),
    (-2276.0089, 35.813, 1.56),
    (-117.954, 1.0, None),  # 15
    (95.8649, 52.621, 1.56),
    (59.426, 21.926, None),
    (INF, 249.86, None),
    (4745.5417, 35.0, 1.56),
    (1103.5766, 13.736, None),  # 20
    (-1937.5263, -13.736, "mirror"),
    (1103.5766, -35.0, 1.56),
    (4745.5417, -209.86, None),
    (353.9951, 209.86, "mirror"),
    (4745.5417, 35.0, 1.56),  # 25
    (1103.5766, 23.736, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6473243B1/embodiment-6")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
out["magnification"] = magnification(lens)
print(json.dumps(out))
