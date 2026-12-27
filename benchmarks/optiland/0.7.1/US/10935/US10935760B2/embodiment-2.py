"""US10935760B2/embodiment-2: miniature camera lens, 7 elements, 5.02 mm, f/1.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.02 / 1.73

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.51, None),  # 1: stop
    (2.069, 0.782, (1.545, 56.1)),
    (-4344.064, 0.129, None),
    (-8.814, 0.3, (1.67, 17.2)),
    (-96.947, 0.1, None),  # 5
    (20.266, 0.26, (1.634, 23.8)),
    (6.886, 0.13, None),
    (INF, 0.157, None),
    (7.585, 0.319, (1.53, 55.8)),
    (11.339, 0.274, None),  # 10
    (8.781, 0.26, (1.669, 19.4)),
    (5.581, 0.397, None),
    (4.8, 1.05, (1.544, 56)),
    (-9.537, 0.63, None),
    (332.331, 0.535, (1.534, 55.9)),  # 15
    (1.848, 0.4, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.16, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.46616, 4.9139e-03, 2.5334e-03, 1.5204e-04, -2.6821e-03, 2.1207e-03, -8.2097e-04, 0.0, 0.0, 0.0),
    3: (0.0000000024222, 2.5138e-02, -1.5072e-02, -2.964e-03, 4.2044e-03, -1.43e-03, 0.0, 0.0, 0.0, 0.0),
    4: (11.124, 6.287e-02, -4.7098e-02, 1.1827e-02, 1.1822e-02, -5.6865e-03, 7.1836e-04, 0.0, 0.0, 0.0),
    5: (90.0, 3.6768e-02, -5.9874e-02, 3.5846e-02, 2.2576e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (2.8957, -5.9311e-03, -2.4273e-02, 2.0901e-02, 2.2538e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-87.757, 1.9714e-02, 1.9243e-02, -6.2369e-02, 8.3496e-02, -5.3203e-02, 1.3488e-02, 0.0, 0.0, 0.0),
    9: (27.272, -8.8871e-02, 6.6172e-02, -1.7808e-01, 1.9856e-01, -1.3214e-01, 3.5821e-02, 0.0, 0.0, 0.0),
    10: (45.699, -9.6573e-02, 6.2336e-02, -9.1785e-02, 5.3611e-02, -2.312e-02, 6.1863e-03, 0.0, 0.0, 0.0),
    11: (-45.741, -1.4898e-01, 1.1114e-01, -2.6465e-02, -3.5465e-02, 2.7034e-02, -5.4322e-03, 0.0, 0.0, 0.0),
    12: (-49.961, -1.4175e-01, 9.1484e-02, -9.7591e-03, -3.2908e-02, 2.3949e-02, -6.637e-03, 6.6047e-04, 0.0, 0.0),
    13: (-9.0849, -5.2677e-02, 1.5678e-02, -1.841e-03, -8.765e-04, -4.0713e-04, 3.2442e-04, -6.7682e-05, 5.9764e-06, -1.9572e-07),
    14: (-90.0, -3.4311e-02, 2.0914e-02, -8.6061e-03, 3.4142e-03, -1.2114e-03, 2.9167e-04, -4.2249e-05, 3.3158e-06, -1.0811e-07),
    15: (90.0, -2.392e-01, 1.5797e-01, -7.0194e-02, 2.1744e-02, -4.4388e-03, 5.7595e-04, -4.5535e-05, 1.9991e-06, -3.7385e-08),
    16: (-10.619, -9.5447e-02, 5.5118e-02, -2.1073e-02, 5.4252e-03, -9.5402e-04, 1.1152e-04, -8.1897e-06, 3.3888e-07, -5.9877e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10935760B2/embodiment-2")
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
