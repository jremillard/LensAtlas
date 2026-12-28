"""US12242135B2/table-3: camera lens, 6 elements, 10.534 mm, f/1.6406. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 10.534 / 1.6406
HALF_FIELD = 29.325

ROWS = [  # radius, thickness, (index, Abbe number)
    (-28.092, 1.0, (1.552, 75.5)),  # 1
    (28.957, 2.24, None),
    (-8.0, 2.8, (1.778, 47.2)),
    (-12.976, 3.383, None),
    (INF, 0.03, None),  # 5: stop
    (12.706, 2.8, (1.595, 68.6)),
    (-41.239, 1.913, None),
    (10.508, 2.83, (1.777, 49.5)),
    (-122.303, 1.082, None),
    (-23.868, 1.068, (1.76, 25)),  # 10
    (8.147, 0.68, None),
    (11.511, 2.8, (1.777, 49.5)),
    (-64.971, 2.722, None),
    (INF, 0.4, (1.519, 64.2)),
    (INF, 0.55, None),  # 15
    (INF, 0.4, (1.519, 64.2)),
    (INF, 5.659, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-0.09881809, 7.53568e-04, 4.31084e-06, -2.453584e-08),
    4: (0.7777624, 5.706888e-04, 3.752684e-06, 7.155995e-09),
    12: (0.0004252814, 6.576068e-06, -4.022184e-09, 4.084082e-09),
    13: (0.0007288455, 1.581817e-05, -1.540529e-07, 1.929469e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12242135B2/table-3")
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
