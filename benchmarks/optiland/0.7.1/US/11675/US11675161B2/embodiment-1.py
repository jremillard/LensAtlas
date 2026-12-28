"""US11675161B2/embodiment-1: telephoto lens, 5 elements, 30 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 30 / 3
HALF_FIELD = 5.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (7.678, 4.6, (1.544, 56.04)),
    (79.235, 4.021, None),
    (-29.068, 1.285, (1.5233, 54.52)),
    (-4.961, 0.0, None),  # 5
    (-4.961, 2.45, (1.6614, 20.41)),
    (-38.614, 0.908, None),
    (-23.75, 2.62, (1.5345, 57.09)),
    (6.412, 2.63, None),
    (9.062, 2.65, (1.6614, 20.41)),  # 10
    (72.144, 6.0, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.24354, 4.9259e-05, 4.7667e-07, 1.6266e-08, -5.0867e-10, -2.4474e-12, 3.7757e-14, 2.8887e-15, -2.1003e-16, -4.4343e-18),
    3: (110.19, 4.3951e-05, -1.386e-06, -4.1577e-08, -1.7008e-09, -3.7469e-12, 1.6654e-13, -1.2155e-14, -1.4512e-16, -5.6567e-18),
    4: (-18.514, -2.7341e-04, -1.213e-05, 8.1971e-08, -4.2784e-08, 4.6467e-10, 6.7316e-11, 4.8193e-12, 1.2936e-13, -3.1561e-14),
    5: (-0.36273, 1.4706e-03, -3.1465e-05, -5.8927e-07, 1.5186e-07, -1.0398e-08, 6.2989e-14, 1.1965e-15, 2.1613e-16, 6.0487e-18),
    6: (-0.36273, 1.4706e-03, -3.1465e-05, -5.8927e-07, 1.5186e-07, -1.0398e-08, 6.2989e-14, 1.1965e-15, 2.1613e-16, 6.0487e-18),
    7: (-71.477, 5.1337e-04, -3.8152e-06, -4.9232e-07, -3.4974e-08, 8.8262e-09, -7.2552e-10, -6.1913e-15, -7.3682e-16, 2.0815e-16),
    8: (33.17, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-1.5254, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.502, -1.0503e-04, -1.366e-05, 7.7478e-08, -2.4102e-08, -5.1442e-10, -4.4341e-10, 1.2467e-11, 9.8336e-13, -6.3991e-14),
    11: (-40.827, -4.0875e-04, -8.7948e-06, -1.4372e-06, 5.887e-08, 1.3012e-10, -1.6007e-11, -4.2627e-11, -2.2183e-12, 3.0694e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11675161B2/embodiment-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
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
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
