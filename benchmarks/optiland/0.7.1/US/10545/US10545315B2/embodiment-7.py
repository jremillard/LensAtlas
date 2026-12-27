"""US10545315B2/embodiment-7: miniature camera lens, 5 elements, 9.59 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 9.59 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.507, None),  # 1: stop
    (2.833, 1.8, (1.545, 56.1)),
    (-12.825, 0.152, None),
    (-6.882, 0.784, (1.65, 21.5)),
    (2.751, 0.378, None),  # 5
    (INF, -0.1, None),
    (2.608, 1.055, (1.661, 20.3)),
    (-5.325, 0.212, None),
    (-2.512, 0.463, (1.661, 20.3)),
    (-11.76, 0.568, None),  # 10
    (-8.702, 0.705, (1.544, 56)),
    (-200.0, 1.296, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 2.067, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.10977, -1.8577e-03, -5.0615e-04, 7.6452e-05, -7.0711e-05, 1.7927e-05, -2.2843e-06, 0.0),
    3: (-99.0, 2.1274e-02, -2.059e-02, 1.0844e-02, -4.3536e-03, 1.139e-03, -1.322e-04, 0.0),
    4: (12.786, 4.653e-02, -3.1468e-02, 1.8955e-02, -7.7852e-03, 1.9417e-03, -2.0365e-04, 0.0),
    5: (-10.111, 5.0047e-02, -2.4214e-02, 1.4457e-02, -2.2696e-03, -5.0344e-04, 3.2834e-05, 0.0),
    7: (-5.8464, -5.0344e-03, -1.9332e-03, -2.4973e-03, 2.1585e-03, 1.1041e-03, -7.0965e-04, 0.0),
    8: (-99.0, -7.4083e-02, 6.7875e-02, -8.1614e-02, 6.0252e-02, -2.1699e-02, 2.8953e-03, 0.0),
    9: (-17.855, 8.2239e-02, -3.7149e-02, -1.2474e-02, 1.5056e-02, 6.1341e-03, -8.7437e-03, 2.0515e-03),
    10: (51.4, 2.0057e-01, -1.1926e-01, 9.0324e-02, -8.589e-02, 6.6129e-02, -2.7788e-02, 4.5595e-03),
    11: (24.796, -2.8513e-02, 4.4313e-03, -4.0148e-02, 7.1412e-02, -6.3208e-02, 2.8417e-02, -5.1721e-03),
    12: (99.0, -4.4281e-02, 1.1817e-03, 3.4416e-03, -3.4632e-03, 1.3159e-03, -2.1773e-04, 2.969e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10545315B2/embodiment-7")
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
