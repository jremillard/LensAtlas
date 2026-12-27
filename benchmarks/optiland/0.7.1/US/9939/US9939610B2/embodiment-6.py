"""US9939610B2/embodiment-6: wide-angle lens, 4 elements, 2.063 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.063 / 2.05
HALF_FIELD = 58.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (-104.4047, 0.7853, (1.5336, 56.2)),  # 1
    (1.2885, 1.2601, None),
    (9.8078, 2.434, (1.84666, 23.8)),
    (-5.6828, 0.05, None),
    (INF, 0.1, None),  # 5: stop
    (3.0861, 0.7035, (1.6345, 23.9)),
    (0.8501, 2.9625, (1.5336, 56.2)),
    (-2.4597, 2.598, None),
    (INF, 0.3, (1.5168, 64.1)),
    (INF, 0.1, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (793.198, -6.88724e-03, 7.02815e-04, -2.0975e-05, 0.0, 0.0),
    2: (-0.622825, -8.16408e-03, -7.77818e-03, 1.15007e-03, 0.0, 0.0),
    6: (-4.44965, -4.49863e-03, 8.75524e-03, -5.8504e-03, 2.06144e-03, 0.0),
    7: (-0.842346, -1.11613e-01, -3.49974e-02, 6.32611e-02, -3.54244e-02, 7.17991e-03),
    8: (-4.10766, -9.65269e-03, 3.41264e-03, 4.78463e-04, -1.01991e-04, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9939610B2/embodiment-6")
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
