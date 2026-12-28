"""US9778439B2/embodiment-6: miniature camera lens, 3 elements, 1.377 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 1699.7
STOP = 1
EPD = 1.377 / 2.2
HALF_FIELD = 42.965

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.01538, None),  # 1: stop
    (0.99946, 0.4573, (1.544, 56.09)),
    (-1.1686, 0.19045, None),
    (-0.25709, 0.13506, (1.642, 22.46)),
    (-0.38562, 0.01416, None),  # 5
    (0.97546, 0.56104, (1.544, 56.09)),
    (1.37305, 0.07384, None),
    (INF, 0.12465, (1.517, 64.13)),
    (INF, 0.38525, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.1110676, -7.777283e-01, 9.284607e+00, -3.220373e+02, 3.948275e+03, -1.21094e+04, -2.741079e+05, 3.28017e+06, -1.301966e+07, 1.330408e+07),
    3: (-49.13818, -5.903434e+00, 6.822082e+01, -1.122836e+03, 1.281233e+04, -8.266124e+04, 2.729844e+05, -3.636673e+05, 4.434106e+03, -7.527641e+03),
    4: (-3.233806, -1.01084e+01, 1.376425e+02, -4.899302e+02, -2.040256e+03, 3.271959e+04, -1.990539e+05, 6.940099e+05, -1.236418e+06, 7.54285e+05),
    5: (-2.778199, -4.870049e+00, 9.27163e+01, -8.091214e+02, 6.865803e+03, -4.071413e+04, 1.376721e+05, -2.386238e+05, 1.855731e+05, -7.965808e+04),
    6: (-59.22462, -5.911731e-01, 8.256159e+00, -1.581175e+02, 1.501177e+03, -8.705582e+03, 3.102656e+04, -6.421165e+04, 6.634256e+04, -2.216931e+04),
    7: (-5.226612, -1.097345e+00, 4.22037e+00, -1.423107e+01, 3.088007e+01, -4.231811e+01, 3.389354e+01, -1.419487e+01, 2.886692e+00, -6.863467e-01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9778439B2/embodiment-6")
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
