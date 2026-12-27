"""US8405919B2/embodiment-3: miniature camera lens, 4 elements, 2.76 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.76 / 2.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.56793, 0.373, (1.544, 55.9)),  # 1
    (6.5153, 0.056, None),
    (INF, 0.354, None),  # 3: stop
    (-11.4286, 0.234, (1.544, 55.9)),
    (11.5256, 0.375, None),  # 5
    (-2.53282, 0.607, (1.53, 55.8)),
    (-0.56658, 0.04, None),
    (1.8482, 0.308, (1.53, 55.8)),
    (0.49612, 0.7, None),
    (INF, 0.3, (1.516, 64.1)),  # 10
    (INF, 0.404, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.763492, 7.98798e-03, -7.55745e-02, 1.05777e-01, -3.58552e-01, -5.77891e-02, 0.0),
    2: (-1.46434, -7.59297e-02, -1.26615e-01, -2.20569e-01, 4.32973e-01, -7.48725e-01, 0.0),
    4: (-30.0, -3.86819e-01, -1.35412e-01, -2.73986e-01, -4.50391e-01, 8.36949e-01, 1.29286e+00),
    5: (5.0, -2.33277e-01, -1.02237e-01, -4.53402e-02, -1.38267e-01, -1.49347e-01, 6.8175e-01),
    6: (-3.80194, 8.26389e-02, -1.16087e-01, 1.20089e-01, -2.21386e-01, 7.17039e-02, -6.45809e-03),
    7: (-4.03643, -2.31093e-01, 1.49539e-01, 7.36144e-02, -7.91198e-02, 1.38314e-02, 7.11293e-05),
    8: (-5.18599, -2.44111e-01, 1.13701e-01, -1.80531e-02, -2.09897e-03, 1.37244e-03, -2.67698e-04),
    9: (-4.71487, -1.50243e-01, 7.0228e-02, -2.69466e-02, 5.50466e-03, -2.5708e-04, -5.75418e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8405919B2/embodiment-3")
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
