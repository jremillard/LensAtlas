"""US10451850B2/embodiment-1: miniature camera lens, 7 elements, 3.836 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.836 / 2.2
HALF_FIELD = 38.42

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.04, None),  # 1: stop
    (42.756, 0.2, (1.6713, 19.24)),
    (16.033, 0.048, None),
    (2.567, 0.42, (1.5445, 55.99)),
    (-11.085, 0.03, None),  # 5
    (4.807, 0.209, (1.9459, 17.98)),
    (3.833, 0.567, None),
    (8.12, 0.458, (1.6713, 19.24)),
    (4.266, 0.32, None),
    (-3.414, 0.913, (1.5352, 56.09)),  # 10
    (-0.845, 0.02, None),
    (-6.52, 0.2, (1.5251, 56.28)),
    (7.344, 0.158, None),
    (2.623, 0.597, (1.7292, 54.67)),
    (1.047, 0.696, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (101.82, -5.015e-02, -4.0337e-03, 7.221e-02, -2.2985e-02, -4.6899e-02, 6.6372e-02, -3.2188e-02),
    3: (-112.49, -8.3936e-02, -1.7498e-02, 2.4949e-01, -2.0397e-01, 1.7282e-02, 9.7876e-02, -6.2775e-02),
    4: (-11.344, 2.1204e-02, -1.725e-01, 2.1908e-01, -7.557e-02, -9.2855e-02, 7.6478e-02, -4.0525e-02),
    5: (77.494, -7.0185e-03, -1.9403e-01, 1.7971e-01, -2.3965e-02, -1.2703e-01, 8.2706e-02, -1.7753e-02),
    6: (0.0, -4.3584e-02, 6.5305e-02, -1.9913e-02, -5.7626e-02, 3.9408e-02, -3.2854e-02, 2.5059e-02),
    7: (0.0, -8.1077e-02, 1.3501e-01, -1.3356e-01, -3.6627e-03, 3.9133e-02, -4.2781e-02, 2.3825e-02),
    8: (-109.25, -1.449e-01, -1.5594e-02, -2.6779e-02, 2.2547e-02, 9.9892e-03, -3.0695e-02, 1.0719e-03),
    9: (4.9499, -1.0341e-01, 1.5501e-03, 2.9812e-03, 8.0634e-04, 1.5557e-03, -1.6402e-03, 3.3388e-04),
    10: (1.174, 1.4717e-02, 2.1543e-02, -9.9099e-03, -8.6218e-05, 1.2913e-03, 3.2746e-04, -3.3261e-04),
    11: (-2.8267, -8.2752e-02, 3.3156e-02, -5.6511e-04, -3.65e-04, -6.0476e-05, -8.0307e-06, -1.5269e-06),
    12: (-104.98, 1.5268e-02, -9.041e-04, -1.8593e-04, -1.9543e-04, 2.8314e-05, 6.8994e-06, -8.7996e-07),
    13: (2.8165, -4.5089e-03, 3.2396e-04, -2.1923e-05, 5.097e-06, 1.6651e-06, 4.1923e-08, -4.0098e-08),
    14: (-10.184, -1.5098e-02, -4.5766e-04, 8.0409e-05, 1.5297e-05, 2.212e-06, -2.3672e-07, -2.7976e-08),
    15: (-6.1516, -2.1329e-02, 2.6606e-03, -3.8996e-04, 3.8993e-05, -2.8838e-06, -3.1979e-08, 1.2326e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10451850B2/embodiment-1")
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
