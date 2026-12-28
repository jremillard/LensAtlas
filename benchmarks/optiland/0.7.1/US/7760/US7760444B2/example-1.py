"""US7760444B2/example-1: camera lens, 4 elements, 3.963 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.963 / 1.8
HALF_FIELD = 32.38

ROWS = [  # radius, thickness, (index, Abbe number)
    (45.537, 0.8406, (1.48749, 70.23)),  # 1
    (4.0797, 7.1198, None),
    (INF, 0.1012, None),  # 3: stop
    (5.9428, 3.3279, (1.804, 46.57)),
    (-10.2399, 1.2726, None),  # 5
    (-4.3138, 0.6348, (1.84666, 23.78)),
    (10.7466, 0.2896, None),
    (4.7716, 2.8497, (1.7432, 49.34)),
    (-5.498, 4.1442, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-4.1504, 3.3499e-03, -3.2612e-05, 2.807e-05, -1.3467e-06),
    9: (-6.247, -9.5526e-05, 2.3083e-04, 4.0406e-05, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7760444B2/example-1")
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
