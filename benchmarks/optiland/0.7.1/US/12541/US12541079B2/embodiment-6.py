"""US12541079B2/embodiment-6: miniature camera lens, 3 elements, 1.11 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.11 / 1.43

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.054, None),  # 1: stop
    (0.8092, 0.308, (1.634, 20.4)),
    (-99.5025, 0.095, None),
    (INF, 0.237, None),
    (-0.2511, 0.16, (1.634, 20.4)),  # 5
    (-0.1443, 0.031, None),
    (-0.2762, 0.393, (1.616, 23.5)),
    (-10.0771, 0.09, None),
    (INF, 0.15, (1.508, 64.2)),
    (INF, 0.226, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (-1.00793, -5.6153252e-02, 2.619681e-01, -5.9507483e+01, 6.6572334e+02, -4.1551005e+03, 8.7439357e+03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -4.2804229e-01, -2.7678104e+01, 5.8068729e+02, -7.6225157e+03, 5.4220219e+04, -1.9709854e+05, 2.8820087e+05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-1.09647, -1.8985906e+01, 8.1219879e+02, -1.7033568e+04, 2.3906902e+05, -2.2155486e+06, 1.3271019e+07, -4.9316502e+07, 1.0329518e+08, -9.3129217e+07, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-3.59494, -2.0957501e+01, 5.9376481e+02, -1.0787438e+04, 1.3963697e+05, -1.2270395e+06, 7.207765e+06, -2.7267229e+07, 6.0224901e+07, -5.89453e+07, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-16.4325, 3.3337291e+01, -1.0417259e+03, 2.4895774e+04, -4.517811e+05, 6.0500354e+06, -5.9293579e+07, 4.2536234e+08, -2.2330584e+09, 8.5311691e+09, -2.3374204e+10, 4.4619894e+10, -5.6218481e+10, 4.1938874e+10, -1.4006972e+10),
    8: (0.0, 8.1122114e-01, -2.7201675e+01, 1.7763994e+02, 3.720043e+03, -9.8905418e+04, 1.125538e+06, -7.8892175e+06, 3.7296104e+07, -1.227289e+08, 2.821579e+08, -4.4469034e+08, 4.5769338e+08, -2.7684574e+08, 7.4536485e+07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12541079B2/embodiment-6")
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
