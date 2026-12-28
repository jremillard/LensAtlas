"""US11391928B2/embodiment-7: telephoto lens, 6 elements, 32.32 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 32.32 / 3.5
HALF_FIELD = 11.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.054, None),  # 1: stop
    (9.137, 1.766, (1.544, 56)),
    (146.277, 0.503, None),
    (19.761, 0.893, (1.71, 15)),
    (10.835, 0.264, None),  # 5
    (27.139, 1.06, (1.544, 56)),
    (41.741, 0.08, None),
    (15.274, 0.517, (1.544, 56)),
    (11.997, 2.222, None),
    (25.744, 1.571, (1.686, 18.4)),  # 10
    (88.735, 0.635, None),
    (6.464, 1.228, (1.535, 56.3)),
    (4.427, 14.28, None),
    (INF, 0.537, (1.517, 64.2)),
    (INF, 3.528, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.01902, 8.2798e-05, -1.3106e-05, 7.9674e-07, -3.1972e-08, 5.7254e-10, -2.4087e-11, 0.0),
    3: (50.0, 1.5936e-04, 2.46e-05, -4.4893e-07, -6.4245e-08, 2.9389e-09, -5.6092e-11, 0.0),
    4: (-1.5077, -2.523e-03, 2.9522e-04, -2.2267e-05, 9.7434e-07, -2.0713e-08, 1.5926e-10, 0.0),
    5: (1.1611, -4.0904e-03, 6.1389e-04, -5.9837e-05, 3.245e-06, -8.7509e-08, 9.2048e-10, 0.0),
    6: (25.395, -3.3677e-04, 2.8925e-04, -3.2547e-05, 1.6962e-06, -3.496e-08, -1.9281e-10, 9.0098e-12),
    7: (23.523, -2.9595e-04, -8.4061e-06, 8.0981e-07, -1.1002e-08, -2.4002e-09, 2.0646e-11, 0.0),
    8: (-44.973, 1.606e-04, 3.7495e-07, -8.9053e-07, 2.3313e-08, 2.7492e-09, -6.5191e-11, 0.0),
    9: (-8.6355, 5.7985e-04, 1.4755e-05, -4.6586e-06, 7.1212e-07, -5.8933e-08, 2.6194e-09, -4.6617e-11),
    10: (4.6879, 1.6379e-03, -1.8998e-04, 2.1296e-05, -1.5239e-06, 6.8137e-08, -1.5235e-09, 1.0968e-11),
    11: (50.0, 1.8616e-03, -2.7202e-04, 3.6028e-05, -3.0811e-06, 1.6521e-07, -4.5178e-09, 4.3543e-11),
    12: (-5.1148, -2.3148e-03, -1.7706e-04, 2.7067e-05, -2.5341e-06, 1.5255e-07, -5.1054e-09, 6.6018e-11),
    13: (-3.036, -2.2509e-03, 2.1003e-05, 5.9971e-07, 1.4607e-07, -1.5228e-08, 5.1521e-10, -6.2414e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11391928B2/embodiment-7")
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
