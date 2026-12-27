"""US9835822B2/embodiment-12: miniature camera lens, 8 elements, 8.58 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 8.58 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.025, 1.071, (1.535, 55.7)),  # 1
    (47.762, 0.323, None),
    (INF, -0.07, None),  # 3: stop
    (8.074, 0.415, (1.66, 20.4)),
    (4.743, 1.269, None),  # 5
    (45.587, 0.291, (1.66, 20.4)),
    (55.237, 0.112, None),
    (74.994, 1.284, (1.53, 55.8)),
    (-85.777, 0.502, None),
    (-62.668, 1.014, (1.535, 55.7)),  # 10
    (-27.546, 0.077, None),
    (-13.025, 0.364, (1.583, 30.2)),
    (13.17, 0.128, None),
    (4.412, 1.661, (1.53, 55.8)),
    (-3.275, 0.828, None),  # 15
    (-9.566, 0.466, (1.535, 55.7)),
    (2.475, 1.05, None),
    (INF, 0.45, (1.517, 64.2)),
    (INF, 0.336, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.28146, 7.8489e-04, -1.3362e-04, 1.3044e-04, -3.4878e-05, 3.9427e-06, 9.1659e-08, 0.0),
    2: (-49.781, -5.183e-03, 2.5389e-03, -5.8842e-04, 7.1879e-05, 4.0742e-06, -1.2069e-06, 0.0),
    4: (-33.149, -1.2582e-02, 6.069e-03, -2.1962e-03, 6.7645e-04, -1.1183e-04, 6.2396e-06, 0.0),
    5: (-16.47, 4.456e-03, -4.8323e-04, -2.3034e-04, 7.6887e-04, -3.4174e-04, 5.0002e-05, 0.0),
    6: (-1.6022, -3.5358e-03, -3.8943e-04, -6.1707e-05, -1.076e-05, -1.1789e-06, 7.2359e-07, 0.0),
    7: (-90.0, -1.5971e-03, -6.3146e-04, -4.4227e-05, -7.4737e-06, 2.659e-06, 0.0, 0.0),
    8: (90.0, -4.2452e-03, -1.5013e-04, -2.3635e-05, 1.6089e-05, -1.4472e-06, 0.0, 0.0),
    9: (45.783, -9.6445e-03, -4.8947e-04, 4.8002e-05, -1.0433e-06, -1.7797e-07, 0.0, 0.0),
    10: (75.528, -1.1147e-02, -7.9172e-04, -5.6164e-05, 1.1729e-05, 2.0984e-07, 0.0, 0.0),
    11: (60.649, -1.484e-02, 8.4013e-04, -1.669e-04, -2.9549e-05, 1.3009e-05, -1.3914e-06, 4.9385e-08),
    12: (9.8813, -4.578e-03, 2.2166e-03, -7.1648e-04, 1.0484e-04, -7.0625e-06, 1.6277e-07, 0.0),
    13: (-67.498, -1.0623e-02, 2.4305e-03, -4.9933e-04, 5.7349e-05, -3.3647e-06, 7.9013e-08, 0.0),
    14: (-10.764, -1.3272e-03, 6.1595e-04, -1.5395e-04, 1.4466e-05, -7.1232e-07, 1.4375e-08, 0.0),
    15: (-6.0035, 5.5529e-03, -4.0632e-05, -4.4555e-05, 2.9303e-06, -7.3162e-08, 4.8414e-10, 0.0),
    16: (-14.276, -1.9481e-02, 1.9029e-03, -9.7463e-05, 3.5196e-06, -9.5955e-08, 1.6256e-09, -1.1112e-11),
    17: (-6.3665, -1.1993e-02, 1.5301e-03, -1.2139e-04, 5.9687e-06, -1.7585e-07, 2.7743e-09, -1.7713e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9835822B2/embodiment-12")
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
