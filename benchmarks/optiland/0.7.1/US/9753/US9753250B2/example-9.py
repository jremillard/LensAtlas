"""US9753250B2/example-9: camera lens, 10 elements, 28.84 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 28.84 / 2.06
HALF_FIELD = 39.825

ROWS = [  # radius, thickness, (index, Abbe number)
    (39.464, 1.5, (1.48749, 70.23)),  # 1
    (15.079, 11.7, None),
    (-18.0, 1.5, (1.72903, 54.04)),
    (-37.07, 0.15, None),
    (72.342, 6.06, (1.741, 52.64)),  # 5
    (-18.763, 1.5, (1.76182, 26.52)),
    (-30.608, 1.92, None),
    (INF, 1.0, None),  # 8: stop
    (1158.277, 3.61, (1.59282, 68.63)),
    (-28.727, 5.21, None),  # 10
    (111.677, 1.2, (1.58313, 59.38)),
    (24.32, 8.81, None),
    (56.848, 4.96, (1.59282, 68.63)),
    (-32.483, 0.15, None),
    (52.159, 5.48, (1.804, 46.57)),  # 15
    (-33.581, 1.5, (1.68893, 31.07)),
    (29.0, 5.74, None),
    (-34.757, 1.5, (1.51633, 64.14)),
    (-106.497, 13.01, None),
    (INF, 2.5, (1.51633, 64.14)),  # 20
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 7.7915e-05, -3.92662e-07, 8.78688e-10),
    4: (0.0, 9.1001e-05, -3.47701e-07, 9.13868e-10),
    11: (0.0, 3.98566e-06, -8.87937e-08, 0.0),
    12: (0.0, 7.36193e-06, -8.32461e-08, 0.0),
    18: (0.0, -1.93895e-05, 0.0, 0.0),
    19: (0.0, 2.7584e-06, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9753250B2/example-9")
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
