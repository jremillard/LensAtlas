"""US11391928B2/embodiment-9: telephoto lens, 6 elements, 30.01 mm, f/3.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 30.01 / 3.52
HALF_FIELD = 7.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.32, None),  # 1
    (7.418, 3.8, (1.62, 60.4)),
    (29.57, 0.317, None),
    (INF, -0.089, None),  # 4: stop
    (14.634, 1.0, (1.639, 23.5)),  # 5
    (6.796, 0.299, None),
    (12.078, 0.635, (1.534, 55.9)),
    (18.818, 0.331, None),
    (16.612, 0.5, (1.639, 23.5)),
    (6.639, 1.199, None),  # 10
    (-38.203, 1.0, (1.669, 19.5)),
    (-8.999, 0.271, None),
    (9.827, 0.6, (1.639, 23.5)),
    (7.301, 2.0, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 15.928, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    5: (-9.3168, -2.0103e-04, -2.1437e-05, 3.0138e-06, -2.0884e-07, 7.5712e-10, 2.2557e-10, 0.0),
    6: (2.0256, -7.1214e-04, -1.012e-04, 2.0212e-05, -4.3995e-06, 4.6562e-07, -1.9135e-08, 0.0),
    7: (9.9611, 9.1897e-04, -2.3568e-04, 5.7824e-05, -1.1799e-05, 1.2969e-06, -4.8405e-08, 0.0),
    8: (25.161, 1.7687e-03, -2.0423e-04, 4.1453e-05, -7.3996e-06, 8.1526e-07, -2.4669e-08, 0.0),
    9: (-1.8089, 1.6192e-04, 1.878e-05, -5.0615e-07, 4.2086e-08, 0.0, 0.0, 0.0),
    10: (0.070049, -1.9027e-04, -1.7497e-05, -8.955e-07, -2.095e-07, 0.0, 0.0, 0.0),
    11: (-5.0, 3.9639e-03, -5.6959e-04, 7.1826e-05, -1.0664e-05, 9.9206e-07, -4.8587e-08, 1.1222e-09),
    12: (-2.3303, 2.3993e-03, -5.8785e-04, 8.9376e-05, -1.3456e-05, 1.2508e-06, -6.3314e-08, 1.4808e-09),
    13: (-20.071, -6.3323e-03, 1.6842e-04, 2.4204e-05, -6.6649e-06, 6.4696e-07, -2.9053e-08, 5.9172e-10),
    14: (-13.87, -5.6886e-03, 4.0525e-04, -3.3668e-05, 2.1584e-06, -1.2889e-07, 6.8796e-09, -1.5533e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11391928B2/embodiment-9")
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
