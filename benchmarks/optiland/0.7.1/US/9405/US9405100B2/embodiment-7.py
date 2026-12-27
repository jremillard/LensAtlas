"""US9405100B2/embodiment-7: miniature camera lens, 6 elements, 3.75 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.75 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.23, None),  # 1: stop
    (1.551, 0.432, (1.544, 55.9)),
    (7.794, 0.078, None),
    (INF, 0.154, None),
    (-5.031, 0.25, (1.64, 23.3)),  # 5
    (8.923, 0.178, None),
    (3.714, 0.514, (1.544, 55.9)),
    (-20.315, 0.522, None),
    (-1.856, 0.572, (1.544, 55.9)),
    (-0.92, 0.039, None),  # 10
    (-4.324, 0.318, (1.64, 23.3)),
    (-7.378, 0.086, None),
    (4.222, 0.472, (1.535, 56.3)),
    (0.996, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.263, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.044079, 1.749e-02, 4.9271e-03, 1.2641e-01, -5.1819e-01, 9.367e-01, -6.4751e-01, 0.0),
    3: (50.0, 9.4783e-04, 5.8422e-02, -2.9751e-01, 6.3338e-01, -8.8581e-01, 2.6447e-01, 0.0),
    5: (-1.0643, 2.2373e-02, 2.4605e-01, -9.9335e-01, 2.0612e+00, -2.6879e+00, 1.2659e+00, 0.0),
    6: (-84.921, -4.9248e-02, 4.5161e-01, -1.0749e+00, 1.7513e+00, -1.7291e+00, 7.3759e-01, 0.0),
    7: (-1.3118, -2.3211e-01, 2.6588e-01, -4.8494e-01, 6.2343e-01, -4.7955e-01, 1.591e-01, 0.0),
    8: (1.0, -1.1809e-01, -1.7947e-02, 1.8494e-02, -2.3733e-03, 3.4599e-03, 0.0, 0.0),
    9: (-0.57148, -4.059e-02, -1.2965e-01, -6.9615e-03, 2.6027e-01, -1.7903e-01, 3.5718e-02, 0.0),
    10: (-1.0341, 1.2497e-01, -2.0774e-01, 1.0877e-01, 2.0113e-02, -1.9185e-02, 2.3228e-03, 0.0),
    11: (-1.2747, -9.6189e-03, -6.6101e-03, -1.9492e-03, -8.6543e-04, -5.6726e-05, 0.0, 0.0),
    12: (-8.2998, -2.0558e-02, -3.2392e-03, -8.0848e-04, -3.8551e-05, 8.0891e-05, 0.0, 0.0),
    13: (-84.741, -1.5776e-01, -9.1813e-03, 9.8789e-02, -7.7556e-02, 2.7755e-02, -4.75e-03, 3.1387e-04),
    14: (-5.1944, -1.3667e-01, 7.454e-02, -2.8848e-02, 7.2957e-03, -1.2091e-03, 1.1933e-04, -5.2507e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9405100B2/embodiment-7")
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
