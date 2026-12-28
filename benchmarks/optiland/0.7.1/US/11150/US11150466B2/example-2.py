"""US11150466B2/example-2: telephoto lens, 17 elements, 490 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 490 / 4
HALF_FIELD = 2.53

ROWS = [  # radius, thickness, (index, Abbe number)
    (198.887, 12.42, (1.618, 63.4)),  # 1
    (2935.195, 69.51, None),
    (132.429, 16.99, (1.437, 95.1)),
    (-230.16, 2.49, (1.713, 53.87)),
    (191.704, 1.69, None),  # 5
    (92.135, 14.23, (1.437, 95.1)),
    (-1701.379, 28.83, None),
    (112.729, 2.8, (1.79952, 42.22)),
    (39.967, 12.26, (1.437, 95.1)),
    (102.785, 47.44, None),  # 10
    (-103.357, 2.4, (1.6779, 55.34)),
    (90.91, 3.8, (1.89286, 20.36)),
    (282.493, 6.2, None),
    (INF, 34.87, None),  # 14: stop
    (68.655, 2.2, (1.72, 41.98)),  # 15
    (46.688, 7.52, (1.497, 81.54)),
    (-132.372, 7.48, None),
    (60.893, 6.41, (1.883, 40.76)),
    (-128.889, 2.0, (1.59522, 67.74)),
    (29.059, 5.24, None),  # 20
    (-64.743, 2.0, (1.713, 53.87)),
    (544.729, 7.64, None),
    (126.785, 8.62, (1.59551, 39.24)),
    (-28.785, 1.8, (1.84666, 23.88)),
    (-49.89, 30.04, None),  # 25
    (-45.013, 1.8, (1.8322, 40.1)),
    (410.829, 8.28, None),
    (133.782, 9.81, (1.51742, 52.43)),
    (-50.319, 38.46, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11150466B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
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
