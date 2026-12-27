"""US9746646B2/embodiment-2: miniature camera lens, 6 elements, 3.906 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.906 / 2.05
HALF_FIELD = 41.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.31, None),  # 1: stop
    (1.51908, 0.6, (1.5441, 56.12)),
    (14.33117, 0.059, None),
    (34.1888, 0.24, (1.6448, 22.44)),
    (3.4789, 0.377, None),  # 5
    (-61.3813, 0.242, (1.6397, 23.53)),
    (-96.57146, 0.078, None),
    (4.91934, 0.372, (1.5441, 56.12)),
    (5.17762, 0.373, None),
    (-7.49478, 0.512, (1.5352, 56.12)),  # 10
    (-1.31517, 0.506, None),
    (-2.877, 0.414, (1.5352, 56.12)),
    (2.41807, 0.52, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.179, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.40088, -3.6777e-03, 2.8909e-02, -2.1526e-02, -9.0835e-03, 1.5311e-02, 1.3637e-02, -2.567e-02),
    3: (0.0, -3.777e-02, 1.0818e-02, 3.5228e-02, -3.8826e-02, -5.6957e-02, 3.2369e-03, 3.6712e-02),
    4: (16.578, -8.8559e-03, 3.1152e-02, 2.1504e-02, 1.9774e-04, -4.2649e-02, -7.0497e-02, 9.3977e-02),
    5: (-2.4633, 2.7059e-02, 2.1201e-02, 9.8279e-02, 3.1597e-02, -1.0982e-01, -1.3285e-01, 1.9187e-01),
    6: (-7669.6, -2.0749e-02, -6.0434e-02, -2.9271e-02, 3.2567e-02, 4.9881e-02, 2.4601e-02, -4.7741e-02),
    7: (5029.1, -2.6963e-02, -7.2019e-02, 4.928e-03, 3.6069e-02, 2.13e-02, -1.8706e-04, -1.1035e-02),
    8: (0.0, -1.3337e-01, 1.0544e-02, 1.0671e-02, 5.8292e-03, 2.301e-03, -4.5915e-04, -1.2376e-03),
    9: (0.0, -1.0851e-01, 1.2129e-02, 4.7722e-03, -1.7231e-03, -8.805e-04, 7.1875e-05, 1.4344e-04),
    10: (7.7607, -1.8893e-02, -1.2732e-02, 1.9952e-03, -1.7485e-03, 9.3804e-05, 1.917e-04, 1.0511e-05),
    11: (-3.7863, -3.5794e-02, 1.7648e-02, -1.1418e-03, -6.7872e-05, -7.6966e-05, -4.3165e-06, 2.9216e-06),
    12: (0.0, -9.3462e-05, 4.019e-03, 5.7923e-05, -2.8853e-05, -2.0041e-06, 6.2658e-08, 5.0407e-08),
    13: (-20.452, -2.7121e-02, 4.0868e-03, -7.5667e-04, 3.2432e-05, 1.5889e-06, 6.4978e-08, 2.698e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9746646B2/embodiment-2")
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
