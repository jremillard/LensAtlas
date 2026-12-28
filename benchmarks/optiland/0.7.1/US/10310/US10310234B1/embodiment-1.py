"""US10310234B1/embodiment-1: miniature camera lens, 7 elements, 3.897 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.897 / 2.1
HALF_FIELD = 38.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.075, None),  # 1: stop
    (48.658, 0.22, (1.6613, 20.37)),
    (16.147, 0.05, None),
    (2.182, 0.625, (1.5352, 56.09)),
    (-9.596, 0.03, None),  # 5
    (5.438, 0.22, (1.651, 21.51)),
    (3.545, 0.594, None),
    (-1885.663, 0.297, (1.6713, 19.24)),
    (7.518, 0.428, None),
    (-8.406, 1.0, (1.713, 53.94)),  # 10
    (-1.056, 0.02, None),
    (19.112, 0.25, (1.5352, 56.09)),
    (2.132, 0.296, None),
    (-40.364, 0.31, (1.5388, 56.07)),
    (1.252, 0.433, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -7.5199e-02, 2.6855e-02, 3.6213e-03, 4.2168e-02, -1.136e-01, 9.7585e-02, -2.9141e-02),
    3: (0.0, -1.1066e-01, 8.623e-02, 2.0409e-02, -1.2798e-01, 1.1275e-01, -3.5027e-02, 7.906e-04),
    4: (-5.8927, 3.6575e-02, 4.5353e-02, -6.5326e-02, 2.9028e-02, -2.8447e-02, 3.6325e-03, 1.1935e-03),
    5: (-134.71, -2.018e-02, -3.9684e-02, 1.0011e-01, -1.517e-01, -1.331e-02, 1.1804e-01, -4.7768e-02),
    6: (0.0, -8.0713e-02, -3.2325e-03, 5.8023e-02, 1.2063e-01, -5.2677e-01, 5.6222e-01, -1.8398e-01),
    7: (0.0, -1.0052e-01, 2.0986e-02, 2.7626e-02, -2.4667e-02, -6.9284e-02, 9.0874e-02, -2.483e-02),
    8: (100.0, -1.7755e-01, -2.9168e-02, -2.27e-02, 1.0708e-02, 3.2026e-03, -2.4965e-02, 1.9022e-02),
    9: (-0.68008, -1.1764e-01, -3.7101e-03, 1.9961e-03, 1.1202e-03, 2.0862e-03, -8.038e-04, 6.2603e-04),
    10: (11.022, -3.5996e-04, 2.4517e-02, -9.3979e-03, -5.5001e-04, 7.6565e-04, 2.2067e-05, -6.3773e-05),
    11: (-4.1668, -5.2639e-02, 3.0577e-02, -1.0022e-03, -5.5706e-04, -1.3984e-04, -3.3398e-05, 1.2892e-05),
    12: (0.0, -2.4426e-02, 1.5369e-04, 8.5976e-05, -2.2966e-04, 1.3936e-05, 6.609e-06, -1.5212e-07),
    13: (-11.454, -3.4229e-02, -1.5616e-03, -1.745e-04, 6.7639e-06, 3.1648e-06, 1.0701e-06, 1.3388e-07),
    14: (0.0, -2.475e-02, 5.7867e-04, 2.2254e-04, 9.5545e-06, -4.0879e-07, -7.7199e-08, 2.7945e-08),
    15: (-10.541, -2.648e-02, 5.6178e-03, -3.8943e-04, -2.0484e-05, -8.5727e-07, 2.6854e-07, 1.2401e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310234B1/embodiment-1")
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
