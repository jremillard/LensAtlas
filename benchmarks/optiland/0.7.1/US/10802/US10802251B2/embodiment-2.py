"""US10802251B2/embodiment-2: camera lens, 5 elements, 10.17 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10.17 / 3.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.566, None),  # 1: stop
    (2.484, 0.917, (1.545, 56)),
    (14.927, 0.339, None),
    (-5.4, 1.312, (1.634, 23.8)),
    (10.901, 0.075, None),  # 5
    (2.968, 1.22, (1.634, 23.8)),
    (2.622, 0.181, None),
    (6.118, 0.38, (1.639, 23.5)),
    (11.108, 0.377, None),
    (12.285, 0.391, (1.66, 20.4)),  # 10
    (13.236, 1.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 3.08, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.054787, -3.8154e-04, -5.7682e-04, 9.1033e-04, -6.271e-04, 1.6935e-04, -6.4078e-06, 0.0),
    3: (90.0, 2.1977e-02, -2.428e-02, 2.7722e-02, -2.1041e-02, 7.9964e-03, -1.1681e-03, 0.0),
    4: (-1.4669, 5.5546e-02, -2.5244e-02, 8.6513e-03, -2.353e-03, 5.7301e-04, -5.5022e-05, 0.0),
    5: (35.479, 6.3873e-02, -5.4551e-02, 2.7533e-02, -4.4088e-03, -5.0265e-04, 5.624e-06, 0.0),
    6: (-0.46147, -2.8516e-03, -1.9166e-02, -1.3417e-02, 3.2888e-02, -1.7422e-02, 2.9088e-03, 0.0),
    7: (0.46878, -2.4315e-02, -1.7817e-01, 2.9977e-01, -2.2918e-01, 8.5134e-02, -1.2274e-02, 0.0),
    8: (-3.3007, 7.2102e-02, -4.1735e-01, 7.673e-01, -6.6345e-01, 2.8455e-01, -5.4949e-02, 3.1481e-03),
    9: (49.933, 4.6257e-02, -4.0315e-01, 8.8411e-01, -8.8015e-01, 4.5129e-01, -1.1605e-01, 1.1839e-02),
    10: (-27.703, -4.4115e-02, -2.7098e-01, 5.6155e-01, -5.2637e-01, 2.597e-01, -6.4874e-02, 6.4603e-03),
    11: (48.081, -6.5778e-02, -4.6896e-02, 1.1458e-01, -1.0164e-01, 4.6174e-02, -1.0596e-02, 9.7017e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10802251B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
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
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
