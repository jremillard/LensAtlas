"""US9086559B2/embodiment-6: miniature camera lens, 5 elements, 2.45 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.45 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.445, 0.496, (1.535, 56.3)),  # 1
    (2.184, 0.145, None),
    (INF, 0.09, None),  # 3: stop
    (939.557, 0.252, (1.53, 55.8)),
    (-8.795, 0.263, None),  # 5
    (-3.812, 0.294, (1.544, 55.9)),
    (-2.876, 0.145, None),
    (-0.899, 0.3, (1.543, 56.5)),
    (-0.848, 0.03, None),
    (0.796, 0.422, (1.543, 56.5)),  # 10
    (0.744, 0.65, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.54, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.99285, -1.1419e-02, 7.439e-02, -2.7391e-01, 1.6137e-01, 5.0319e-01, -8.4357e-01, 0.0),
    2: (-0.15661, 1.049e-01, -6.5022e-01, 1.9882e+00, -6.5932e+00, 6.6491e+00, -3.7835e+00, 0.0),
    4: (1.0, -3.0849e-01, 2.035e-01, -6.7124e+00, 1.8098e+01, -1.4236e+01, 7.866e+00, 0.0),
    5: (-30.158, -2.2632e-01, 3.6096e-02, -1.5438e+00, 1.9133e-01, -1.3776e+00, 5.3088e-01, 0.0),
    6: (-1.5297, -1.904e-01, 1.598e-01, 2.8911e-03, -6.4853e-01, 2.678e-01, -7.9556e-02, 0.0),
    7: (-1.0, -4.7016e-01, 1.0128e+00, -1.0695e+00, 4.6012e-01, -5.4674e-02, 0.0, 0.0),
    8: (-4.1674, -3.4441e-01, 1.2178e+00, -1.7562e+00, 1.459e+00, -7.9159e-01, 2.6974e-01, -4.2103e-02),
    9: (-3.1454, -3.6649e-01, 6.6671e-01, -7.7979e-01, 6.0531e-01, -2.6602e-01, 5.9878e-02, -5.4374e-03),
    10: (-2.0637, -1.7194e-01, 6.0695e-02, -1.4436e-02, 2.7844e-03, -7.3737e-04, 1.5355e-04, -1.0794e-05),
    11: (-2.3214, -1.2264e-01, 4.0941e-02, -9.0161e-03, 1.0386e-03, -6.2155e-05, -9.5482e-06, 1.9671e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9086559B2/embodiment-6")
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
