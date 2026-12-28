"""US9671588B2/embodiment-8: miniature camera lens, 6 elements, 3.92 mm, f/2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
IMAGE_RADIUS = -66.0
STOP = 1
EPD = 3.92 / 2.28

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.145, None),  # 1: stop
    (2.105, 0.3, (1.544, 55.9)),
    (1.814, 0.078, None),
    (1.55, 0.437, (1.544, 55.9)),
    (100.0, 0.114, None),  # 5
    (-17.344, 0.24, (1.64, 23.5)),
    (3.634, 0.228, None),
    (3.479, 0.422, (1.544, 55.9)),
    (5.198, 0.348, None),
    (-39.154, 1.084, (1.544, 55.9)),  # 10
    (-1.235, 0.05, None),
    (3.049, 0.457, (1.544, 55.9)),
    (0.828, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.724, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.4899, -4.5205e-02, 5.1197e-02, -4.0943e-02, -8.6014e-03, 1.51e-04, -1.2201e-12, -2.2709e-13),
    3: (-9.8839, -1.2247e-01, 6.0345e-02, -6.6411e-02, -5.0626e-03, -7.1739e-04, 7.0003e-12, 9.4712e-13),
    4: (-6.8085, -3.2748e-02, -7.3451e-02, 1.2284e-03, -3.0791e-02, -3.5962e-04, -8.4906e-04, -2.7109e-12),
    5: (90.0, 4.9659e-02, -2.4952e-01, 2.126e-01, -8.5375e-02, 3.8509e-04, 3.1939e-04, 4.6755e-12),
    6: (-90.0, 1.379e-01, -3.3291e-01, 4.257e-01, -2.3612e-01, 4.7718e-02, 5.3133e-05, 1.5149e-04),
    7: (6.1144, 5.382e-02, -1.0592e-01, 1.1785e-01, -5.9685e-02, 1.1319e-02, 5.2256e-06, -2.1479e-05),
    8: (-46.73, -5.4516e-03, -3.1108e-02, 6.8351e-03, 1.7495e-02, -5.2383e-03, -2.7941e-06, -6.5874e-06),
    9: (-15.373, -1.0078e-01, 3.075e-02, -1.5314e-02, -1.4654e-02, 2.1011e-02, -5.2369e-03, -1.056e-05),
    10: (90.0, 4.2271e-02, -1.2529e-01, 1.3527e-01, -9.715e-02, 3.6467e-02, -5.2777e-03, -1.6489e-04),
    11: (-7.1106, -2.3773e-02, -1.9586e-02, 3.1412e-02, -9.8738e-03, 2.4407e-04, 3.4269e-04, -4.3067e-05),
    12: (0.49048, -2.2898e-01, 6.3251e-02, 2.0475e-03, -5.6386e-03, 1.4705e-03, -1.6603e-04, 6.9222e-06),
    13: (-4.5643, -1.1128e-01, 5.3012e-02, -1.9274e-02, 4.7017e-03, -7.3304e-04, 6.4713e-05, -2.4059e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9671588B2/embodiment-8")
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
    lens.surfaces.add(index=len(table) + 1, radius=IMAGE_RADIUS)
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
