"""US10268022B1/embodiment-2: miniature camera lens, 7 elements, 3.95 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.95 / 2.05
HALF_FIELD = 37.495

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.076, None),  # 1: stop
    (3.814, 0.18, (1.6713, 19.24)),
    (2.548, 0.102, None),
    (3.231, 0.575, (1.5445, 55.99)),
    (-13.125, 0.03, None),  # 5
    (3.547, 0.304, (1.6713, 19.24)),
    (3.661, 0.492, None),
    (10.141, 0.48, (1.8211, 24.06)),
    (4.782, 0.351, None),
    (-9.873, 1.049, (1.5352, 56.12)),  # 10
    (-1.039, 0.02, None),
    (7.67, 0.516, (1.5352, 56.12)),
    (4.852, 0.1, None),
    (4.967, 0.374, (1.5352, 56.12)),
    (1.113, 1.154, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.366, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.13838, -2.4334e-02, -1.0112e-02, 6.5882e-03, 5.117e-03, -7.1469e-03, 3.1132e-03, 0.0),
    3: (-1.4308, -1.1193e-02, -2.6884e-03, 3.2625e-03, 1.1245e-03, -2.7368e-03, 6.5571e-03, 0.0),
    4: (-4.5519, -1.2242e-02, -1.6413e-02, -1.9836e-02, -4.9202e-03, 6.3946e-03, -6.7241e-03, 0.0),
    5: (134.36, -6.1214e-02, -1.8112e-02, -5.6247e-03, -1.2121e-03, 8.8777e-04, -2.5403e-03, -6.9736e-05),
    6: (0.0, -6.7295e-04, 7.7707e-03, 3.2124e-03, -4.8276e-03, 1.7701e-05, 1.7295e-04, -3.6178e-04),
    7: (0.0, -2.5531e-04, 1.3829e-02, 3.832e-03, -1.9903e-03, -3.9229e-03, 3.0958e-04, -7.4762e-04),
    8: (18.51, -1.0623e-01, -9.8341e-03, -1.0104e-02, 5.7514e-03, 5.7401e-03, 8.0081e-04, -2.4575e-03),
    9: (8.3725, -7.1548e-02, -6.3801e-03, 2.3486e-04, -6.5661e-04, -1.0261e-04, 0.0, 0.0),
    10: (-9.7497, 2.5138e-03, 1.5547e-02, -8.0683e-03, -2.7868e-04, 4.1459e-04, 0.0, 0.0),
    11: (-2.926, -6.8875e-02, 1.9016e-02, -1.6612e-03, 6.1005e-04, 0.0, 0.0, 0.0),
    12: (8.4763, -2.2947e-02, 1.4749e-03, 7.4614e-05, -1.5525e-05, 0.0, 0.0, 0.0),
    13: (-0.74109, -1.4252e-03, -4.5696e-05, -1.0021e-05, -1.46e-06, 0.0, 0.0, 0.0),
    14: (-0.65181, 2.7737e-04, -2.0086e-04, -1.2266e-05, 8.8248e-07, 0.0, 0.0, 0.0),
    15: (-4.7637, -9.8315e-03, 1.9717e-03, -2.1111e-04, 7.7554e-06, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10268022B1/embodiment-2")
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
