"""US9823442B2/embodiment-2: miniature camera lens, 5 elements, 4.688 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.688 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.303, None),  # 1: stop
    (2.816969347, 0.738, (1.565, 58)),
    (23.89117189, 0.435, None),
    (-12.32714604, 0.2, (1.64, 23.3)),
    (14.24238845, 0.457, None),  # 5
    (12.32710194, 0.651, (1.65, 21.4)),
    (14.86484313, 0.172, None),
    (-4.825384971, 2.269, (1.565, 58)),
    (-1.441501731, 0.05, None),
    (2.022492061, 0.681, (1.607, 26.6)),  # 10
    (1.012476983, 1.0, None),
    (INF, 0.2, (1.517, 64.13)),
    (INF, 0.923, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.3669418, 7.805126e-03, 2.015232e-03, -1.037964e-04, 4.549866e-04, -1.892543e-04, 5.011209e-05),
    3: (47.53379, 7.177354e-03, 3.823555e-04, 2.259642e-04, -1.935786e-04, 6.553195e-05, 1.968792e-06),
    4: (-50.0, -2.330407e-03, 1.375999e-03, -6.637006e-04, 5.724182e-04, -5.787333e-04, 1.816366e-04),
    5: (40.58347, -2.117075e-02, 4.973055e-03, -8.232095e-04, -1.096281e-03, 4.049839e-04, -1.899176e-05),
    6: (20.13921, -6.139002e-02, -8.689832e-03, -3.239466e-03, 9.659867e-04, -1.211179e-04, -2.3621e-04),
    7: (35.4171, -5.631387e-03, -6.92744e-03, 1.300116e-03, 1.109685e-04, -1.567888e-04, 2.445907e-05),
    8: (-23.94674, 1.103233e-02, 4.546929e-03, -2.573737e-03, -1.071445e-04, 1.569467e-04, -1.536062e-05),
    9: (-2.637194, -1.437934e-02, -1.694017e-03, 4.304842e-04, 1.401032e-05, -2.500616e-05, 3.437496e-06),
    10: (-7.050621, -7.292331e-03, -1.439686e-03, 1.936612e-04, -1.373793e-05, 1.878265e-06, -1.141699e-07),
    11: (-3.46316, -1.376213e-02, 1.097565e-03, -1.249126e-04, 2.199092e-06, 7.633947e-07, -4.116652e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9823442B2/embodiment-2")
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
