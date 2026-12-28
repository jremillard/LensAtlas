"""US9383565B2/embodiment-1: telephoto lens, 3 elements, 195.02 mm, f/11.11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1
EPD = 195.02 / 11.11
HALF_FIELD = 3.23

ROWS = [  # radius, thickness, (index, Abbe number) at the e line
    (INF, 180.0, None),  # 1: stop
    (244.082, 4.1, (1.489, 70.2)),
    (-230.574, 0.504, None),
    (95.7844, 2.58, (1.652, 33.6)),
    (58.2937, 4.8, (1.489, 70.2)),  # 5
    (153.9989, 185.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9383565B2/embodiment-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterialE(*glass) if glass else "air",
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
