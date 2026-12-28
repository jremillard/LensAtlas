"""US11307391B2/embodiment-3: telephoto lens, 7 elements, 125.92 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10  # not given in the patent
EPD = 125.92 / 1.85
HALF_FIELD = 9.646

ROWS = [  # radius, thickness, (index, Abbe number)
    (83.194, 8.884, (1.84666, 23.78)),  # 1
    (1523.994, 6.414, None),
    (46.967, 13.028, (1.497, 81.61)),
    (-205.07, 2.702, (1.85478, 24.8)),
    (38.316, 8.519, None),  # 5
    (41.665, 9.008, (1.72916, 54.67)),
    (-903.566, 2.438, None),
    (-318.152, 2.107, (1.85883, 30)),
    (39.118, 18.497, None),
    (INF, 9.254, None),  # 10: stop
    (138.564, 6.703, (1.85883, 30)),
    (-64.449, 21.202, None),
    (-52.467, 1.282, (1.8061, 33.27)),
    (-181.546, 34.799, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11307391B2/embodiment-3")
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
