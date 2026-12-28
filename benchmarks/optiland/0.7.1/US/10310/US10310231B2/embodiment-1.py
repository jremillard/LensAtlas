"""US10310231B2/embodiment-1: miniature camera lens, 7 elements, 3.882 mm, f/2.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.882 / 2.13
HALF_FIELD = 37.39

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.06, None),  # 1: stop
    (2.04, 0.24, (1.6509, 21.52)),
    (1.426, 0.087, None),
    (2.104, 0.459, (1.5352, 56.09)),
    (20.314, 0.065, None),  # 5
    (5.942, 0.416, (1.713, 53.94)),
    (132.629, 0.567, None),
    (6.175, 0.35, (1.6613, 20.37)),
    (4.846, 0.548, None),
    (-4.046, 0.7, (1.5352, 56.09)),  # 10
    (-0.903, 0.03, None),
    (8.999, 0.316, (1.713, 53.94)),
    (2.018, 0.08, None),
    (1.626, 0.315, (1.6447, 22.48)),
    (0.893, 0.551, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-5.3948, -5.6861e-02, 2.4811e-02, -8.0217e-03, -3.3178e-02, 4.2834e-02, -1.7756e-02, 1.085e-03),
    3: (-4.8309, -2.2036e-02, -1.9282e-02, 8.528e-03, 3.3285e-03, -9.8347e-03, 9.4252e-03, -5.4867e-03),
    4: (-1.4831, -5.7628e-02, 1.8931e-02, 1.4473e-02, -1.3256e-02, 3.7798e-03, 6.37e-03, -9.5008e-03),
    5: (0.0, -6.2211e-02, 4.315e-02, -2.9955e-04, 1.9965e-02, -1.0087e-02, -1.2306e-02, 2.3997e-03),
    6: (0.0, -5.7281e-02, 2.2056e-02, 5.9245e-03, -6.0541e-03, -1.0884e-03, -1.8697e-04, -1.3261e-03),
    7: (0.0, -5.7389e-02, 6.4591e-03, -1.1908e-02, 5.2403e-03, 6.4532e-04, -6.4854e-04, -3.7679e-04),
    8: (0.0, -1.2127e-01, 1.1667e-02, -6.3839e-03, 9.3806e-03, -3.2608e-04, 4.8676e-04, -6.9198e-04),
    9: (0.0, -9.8967e-02, 1.4944e-02, -3.7877e-03, 2.6258e-03, 1.8865e-03, -7.9628e-04, -9.7423e-05),
    10: (6.2767, -3.6579e-03, 1.907e-02, -7.9318e-03, 5.9347e-04, 4.986e-04, 1.8926e-04, -1.2729e-04),
    11: (-3.9029, -4.9008e-02, 3.1432e-02, -3.6598e-03, -3.6416e-04, -1.1574e-05, 2.5159e-05, -4.084e-07),
    12: (0.0, -2.0877e-02, 1.5751e-03, -2.8477e-04, -2.8964e-05, -1.8477e-05, 1.4481e-05, -1.7831e-06),
    13: (-13.519, -4.5647e-03, -3.5723e-03, 2.4699e-04, 8.7678e-06, -8.9651e-06, 1.008e-07, 5.7473e-08),
    14: (-6.8373, -3.5046e-02, 1.0446e-03, 2.6456e-04, -1.3674e-05, -2.0377e-06, -4.0424e-07, 1.7205e-09),
    15: (-4.8589, -3.6354e-02, 4.457e-03, -2.6128e-04, 7.6344e-06, 1.0738e-06, -1.8061e-07, -5.3913e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310231B2/embodiment-1")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
