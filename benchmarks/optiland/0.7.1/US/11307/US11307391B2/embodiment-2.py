"""US11307391B2/embodiment-2: telephoto lens, 9 elements, 124.905 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10  # not given in the patent
EPD = 124.905 / 2.88
HALF_FIELD = 9.765

ROWS = [  # radius, thickness, (index, Abbe number)
    (59.935, 6.296, (1.84666, 23.78)),  # 1
    (-925.86, 0.3, None),
    (31.98, 9.463, (1.497, 81.61)),
    (-126.259, 1.0, (1.85478, 24.8)),
    (26.208, 8.484, None),  # 5
    (29.318, 6.757, (1.72916, 54.67)),
    (-266.015, 1.891, None),
    (-312.891, 1.0, (1.834, 37.35)),
    (27.536, 14.255, None),
    (INF, 1.424, None),  # 10: stop
    (115.105, 4.373, (1.84666, 23.78)),
    (-42.874, 0.3, None),
    (210.096, 1.0, (1.83481, 42.72)),
    (49.131, 16.293, None),
    (-24.308, 1.934, (1.84666, 23.78)),  # 15
    (-55.603, 5.591, None),
    (74.835, 3.505, (1.64769, 33.84)),
    (-396.523, 32.434, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11307391B2/embodiment-2")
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
