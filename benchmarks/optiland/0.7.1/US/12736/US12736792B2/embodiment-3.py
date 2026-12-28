"""US12736792B2/embodiment-3: microscope objective, 9 elements, 21 mm, f/1.3125. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 21 / 1.3125
HALF_FIELD = 4.11

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -9.468, None),  # 1: stop
    (-15.262, 1.253, (1.618, 63.41)),
    (21.128, 1.363, (2.0007, 25.43)),
    (71.236, 7.262, None),
    (-45.197, 15.331, (1.883, 40.85)),  # 5
    (-28.901, 0.1, None),
    (-284.756, 2.506, (1.8501, 30.06)),
    (40.447, 0.0, None),
    (40.447, 5.194, (1.5928, 68.34)),
    (-51.991, 4.845, None),  # 10
    (28.309, 10.5, (1.4378, 94.52)),
    (-38.266, 0.0, None),
    (-38.266, 1.0, (1.8467, 23.79)),
    (30.414, 0.0, None),
    (30.414, 2.654, (1.4565, 90.47)),  # 15
    (-58.062, 0.313, None),
    (28.951, 5.957, (1.946, 17.94)),
    (144.673, 32.725, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12736792B2/embodiment-3")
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
