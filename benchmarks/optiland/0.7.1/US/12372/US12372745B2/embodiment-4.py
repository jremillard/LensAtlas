"""US12372745B2/embodiment-4: wide-angle lens, 5 elements, 2.295 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.295 / 2.4
HALF_FIELD = 54.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.065, 0.3, (1.544, 56.114)),  # 1
    (3.261, 0.251, None),
    (INF, 0.003, None),  # 3: stop
    (17.907, 0.938, (1.708, 49.02)),
    (-1.068, 0.1, None),  # 5
    (14.987, 0.24, (1.661, 20.37)),
    (1.722, 0.533, None),
    (-2.71, 0.759, (1.544, 56.114)),
    (-1.066, 0.1, None),
    (1.014, 0.302, (1.534, 55.771)),  # 10
    (0.604, 0.364, None),
    (INF, 0.219, (1.517, 64.167)),
    (INF, 0.491, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-99.0, 2.7959e-01, -9.642e-02, -5.3897e-01, 4.0418e+00, -1.391e+01, 2.7452e+01, -3.1385e+01, 1.9131e+01, -4.7775e+00),
    2: (5.7102, 5.2674e-01, 4.6645e-01, -1.0359e+01, 1.1901e+02, -7.5619e+02, 2.8957e+03, -6.458e+03, 7.6069e+03, -3.6011e+03),
    4: (-7.0295, -1.4571e-02, -1.2892e-01, 6.7214e+00, -2.7613e+02, 4.1786e+03, -3.2976e+04, 1.4356e+05, -3.2715e+05, 3.0497e+05),
    5: (-3.1604, -1.2358e-01, -1.6202e+00, 1.2185e+01, -6.0528e+01, 1.9386e+02, -4.0257e+02, 5.2303e+02, -3.8609e+02, 1.232e+02),
    6: (99.0, -9.5731e-02, -9.511e-01, 5.8529e+00, -1.9854e+01, 3.7415e+01, -3.4865e+01, 6.0153e+00, 1.4691e+01, -8.5216e+00),
    7: (-4.9452, -1.903e-01, 4.885e-01, -1.5545e+00, 5.7264e+00, -1.6294e+01, 2.9497e+01, -3.167e+01, 1.848e+01, -4.5231e+00),
    8: (-12.126, 2.7447e-02, -1.6079e-01, 1.3045e-01, 5.7346e-01, -1.3165e+00, 1.272e+00, -6.794e-01, 2.0237e-01, -2.7688e-02),
    9: (-1.341, 1.8311e-02, 1.1622e-01, -7.1911e-01, 1.5243e+00, -1.6899e+00, 1.1403e+00, -4.6643e-01, 1.0496e-01, -9.8982e-03),
    10: (-2.6504, -4.5413e-01, 1.2546e-01, -5.2695e-03, 1.4875e-01, -2.1773e-01, 1.2911e-01, -3.8689e-02, 5.828e-03, -3.5198e-04),
    11: (-1.4111, -7.7987e-01, 8.2409e-01, -6.2439e-01, 3.4041e-01, -1.2952e-01, 3.2892e-02, -5.2537e-03, 4.7373e-04, -1.8296e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12372745B2/embodiment-4")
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
