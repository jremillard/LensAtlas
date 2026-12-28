"""US12372745B2/embodiment-2: wide-angle lens, 5 elements, 2.034 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 3
EPD = 2.034 / 2.29
HALF_FIELD = 52.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.716, 0.3, (1.534, 55.77)),  # 1
    (5.516, 0.274, None),
    (INF, -0.031, None),  # 3: stop
    (2.936, 0.742, (1.544, 56.114)),
    (-1.132, 0.128, None),  # 5
    (2.475, 0.24, (1.727, 23.51)),
    (1.321, 0.438, None),
    (-2.131, 0.683, (1.544, 56.114)),
    (-0.748, 0.245, None),
    (1.106, 0.249, (1.636, 23.785)),  # 10
    (0.588, 0.403, None),
    (INF, 0.21, (1.517, 64.167)),
    (INF, 0.42, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (11.267, 5.7566e-01, -1.0234e+00, 2.1987e+00, -4.2342e+00, 3.9438e+00, 2.8497e+00, -1.1459e+01, 1.114013e+01, -3.8003e+00),
    2: (52.07, 9.4591e-01, -1.0033e+00, -6.1619e+00, 1.4033e+02, -1.2006e+03, 5.6856e+03, -1.5507e+04, 2.2737e+04, -1.3851e+04),
    4: (12.364, 1.7339e-01, -1.496e+00, 1.9022e+01, -2.5319e+02, 2.2119e+03, -1.2663e+04, 4.5042e+04, -8.9704e+04, 7.5996e+04),
    5: (-2.7267, -3.8583e-01, 1.0441e+00, -6.8863e+00, 3.2727e+01, -1.3472e+02, 3.9588e+02, -7.309e+02, 7.4392e+02, -3.1968e+02),
    6: (-52.718, -1.5027e-01, -4.2986e-01, 2.5258e+00, -1.6794e+01, 6.5889e+01, -1.6598e+02, 2.6763e+02, -2.4935e+02, 1.0172e+02),
    7: (-7.1671, -1.4643e-01, 2.4504e-01, 3.7233e-02, -4.2494e+00, 1.7291e+01, -3.5859e+01, 4.3595e+01, -2.9701e+01, 8.8308e+00),
    8: (-11.728, -3.9625e-03, -1.8291e-01, 7.0218e-01, -5.6064e-02, -2.3756e+00, 5.1602e+00, -5.8016e+00, 3.5473e+00, -9.2869e-01),
    9: (-1.4332, 3.1003e-01, -1.4448e+00, 4.0767e+00, -8.4157e+00, 1.2785e+01, -1.3564e+01, 9.5834e+00, -3.9863e+00, 7.1861e-01),
    10: (-3.7645, -1.8561e-01, -1.0105e+00, 3.0818e+00, -4.7208e+00, 4.4249e+00, -2.6215e+00, 9.5459e-01, -1.9447e-01, 1.694e-02),
    11: (-1.5923, -9.0565e-01, 1.1998e+00, -1.1013e+00, 6.897e-01, -2.908e-01, 8.0281e-02, -1.3772e-02, 1.3141e-03, -5.209e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12372745B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, HALF_FIELD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(ROWS, EPD, HALF_FIELD))
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
