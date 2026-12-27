"""US10175458B2/embodiment-7: miniature camera lens, 5 elements, 8.82 mm, f/2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 8.82 / 2.82

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 4.3, (1.883, 40.8)),  # 1
    (INF, 1.06, None),
    (INF, -0.56, None),  # 3: stop
    (2.134, 1.079, (1.545, 56.1)),
    (-10.364, 0.091, None),  # 5
    (-3.04, 0.372, (1.639, 23.3)),
    (2.186, 0.116, None),
    (1.637, 1.025, (1.66, 20.4)),
    (10.359, 0.381, None),
    (-1.796, 0.35, (1.639, 23.3)),  # 10
    (-2.607, 0.346, None),
    (-46.68, 0.499, (1.544, 56)),
    (-200.0, 3.0, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 1.273, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (-0.011539, -6.2727e-03, -2.2886e-03, -4.5969e-04, -3.5255e-05, -9.1778e-05, 0.0),
    5: (4.0906, 5.1584e-02, -2.5462e-02, -4.3351e-03, 5.7551e-03, -1.6913e-03, 1.8589e-04),
    6: (-0.16303, 2.0292e-01, -1.544e-01, 8.3841e-02, -3.1251e-02, 6.5926e-03, -5.6079e-04),
    7: (-0.20382, -2.7941e-02, 2.0421e-01, -3.5376e-01, 3.1018e-01, -1.2965e-01, 1.9736e-02),
    8: (-0.1409, -1.864e-01, 2.5653e-01, -3.1616e-01, 2.2398e-01, -7.3636e-02, 8.1864e-03),
    9: (1.6628, -3.9517e-02, 2.659e-02, -6.4304e-02, 4.1599e-02, 4.7085e-03, -5.7766e-03),
    10: (-0.11262, 1.5157e-01, 1.9259e-02, -1.4437e-01, 1.4478e-01, -5.6801e-02, 5.1333e-03),
    11: (-0.52455, 1.2044e-01, 5.1338e-02, -1.0774e-01, 1.1552e-01, -6.2406e-02, 1.314e-02),
    12: (35.282, -1.2267e-01, 5.1687e-02, -4.6477e-02, 4.0035e-02, -2.1902e-02, 5.8309e-03),
    13: (-90.0, -1.0037e-01, 3.1136e-02, -1.4939e-02, 3.7773e-03, -4.6775e-04, -6.6419e-05),
}  # fmt: skip

ELEMENTS = {1: 4, 2: 6, 3: 8, 4: 10, 5: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10175458B2/embodiment-7")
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
