"""US8817390B2/embodiment-6: miniature camera lens, 4 elements, 2.121 mm, f/2.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.121 / 2.41
HALF_FIELD = 37.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.00776751, None),  # 1: stop
    (1.469, 0.542, (1.534622, 56.1603)),
    (-1.3409, 0.155, None),
    (-0.8873, 0.27, (1.61422, 25.5765)),
    (-11.4478, 0.127, None),  # 5
    (-4.8349, 0.552, (1.544135, 55.9763)),
    (-0.4297, 0.02, None),
    (-5.4294, 0.329, (1.534622, 56.1603)),
    (0.5369, 0.3, None),
    (INF, 0.3, (1.514798, 54.1983)),  # 10
    (INF, 0.4077, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.2, -2.873e-01, 2.697e+00, -3.011e+01, 1.165e+02, -2.258e+02, 0.0, 0.0),
    3: (-2.55, -8.582e-01, -3.02e-01, 8.824e-01, -3.917e+00, -4.25e+00, 0.0, 0.0),
    4: (0.01, -4.147e-01, -4.136e+00, 3.707e+01, -1.071e+02, 1.218e+02, 0.0, 0.0),
    5: (-390.0, -2.207e-01, 1.19e+00, -1.235e+01, 4.705e+01, -7.913e+01, 5.133e+01, 0.0),
    6: (-155.0, -8.23e-02, 1.543e+00, -1.018e+01, 2.321e+01, -2.487e+01, 1.277e+01, -4.992e-01),
    7: (-3.9, -7.161e-01, 2.924e+00, -6.898e+00, 1.146e+01, -9.341e+00, -3.481e-01, 4.531e+00),
    8: (0.0, 1.02e-01, -1.271e+00, 2.453e+00, -1.681e+00, 0.0, 0.0, 0.0),
    9: (-7.7, -4.491e-01, 7.841e-01, -1.53e+00, 2.141e+00, -1.815e+00, 8.12e-01, -1.503e-01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8817390B2/embodiment-6")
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
