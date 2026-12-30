"""Lithography lens with two mirrors on one axis for 157 nm, 4 times smaller, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.157  # um
STOP = 15
EPD = 1.0  # no value depends on it
DISTANCE = 75.685  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 1.372961e-08, 3.473252e-13, -3.19572e-16, 9.094243e-20, -1.434764e-23, 1.206555e-27, -4.210407e-32),
    3: (0.0, 2.151239e-08, 9.541648e-12, 4.776084e-16, 7.380865e-20, -2.06359e-23, 4.825958e-27, -5.593776e-31),
    5: (0.0, 4.532898e-09, 1.823606e-12, 1.222571e-16, 1.631434e-20, -8.711867e-25, 2.964757e-28, 1.525109e-33),
    7: (0.0, 2.151239e-08, 9.541648e-12, 4.776084e-16, 7.380865e-20, -2.06359e-23, 4.825958e-27, -5.593776e-31),
    10: (0.0, 5.040814e-10, 2.625973e-13, -1.989714e-17, 9.422664e-22, -2.700833e-26, 4.650686e-31, -4.262218e-36),
    11: (0.0, -5.072499e-09, 1.389868e-13, -1.647184e-17, 3.468047e-22, 3.873194e-28, -2.799981e-31, 4.425078e-37),
    14: (0.0, 3.310157e-08, 2.186614e-12, 3.087404e-16, -3.918557e-20, 1.130858e-23, -1.107497e-27, 6.460332e-32),
    17: (0.0, 1.858529e-07, 1.966297e-11, 2.828536e-15, 2.203369e-19, 1.18889e-22, -2.552801e-26, 7.612208e-30),
    20: (0.0, -1.667572e-07, -3.379925e-11, 7.374563e-15, -5.503285e-19, 1.402677e-23, 2.115981e-27, -8.027962e-31),
    22: (0.0, -4.993819e-08, 7.233187e-12, -2.042203e-15, 3.653495e-20, -2.309114e-22, -5.309629e-26, 5.80427e-30),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (297.627, 19.775, 1.56),  # 1
    (-1115.696, 328.484, None),
    (-160.548, 18.0, 1.56),
    (2147.16, 22.18, None),
    (-203.139, -22.18, "mirror"),  # 5
    (2147.16, -18.0, 1.56),
    (-160.548, -313.164, None),
    (INF, 365.344, "mirror"),
    (1040.329, 38.055, 1.56),
    (-387.846, 1.0, None),  # 10
    (190.26, 45.524, 1.56),
    (634.071, 120.149, None),
    (249.471, 18.0, 1.56),
    (127.136, 325.385, None),
    (INF, 1.0, None),  # 15
    (234.78, 33.014, 1.56),
    (-336.281, 1.0, None),
    (144.606, 35.0, 1.56),
    (968.534, 16.804, None),
    (-793.316, 35.0, 1.56),  # 20
    (-100.0, 1.0, None),
    (88.381, 25.0, 1.56),
    (INF, 32.947, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6995918B2/example-2")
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
out["magnification"] = abs(magnification(lens))
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
