"""US12736792B2/embodiment-1: microscope objective, 9 elements, 20.014 mm, f/1.588. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 20.014 / 1.588
HALF_FIELD = 4.31

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -5.79, None),  # 1: stop
    (-15.055, 1.05, (1.618, 63.41)),
    (24.448, 0.0, None),
    (24.448, 3.4, (2.0007, 25.43)),
    (98.159, 3.46, None),  # 5
    (-34.593, 14.03, (1.883, 40.85)),
    (-27.716, 0.56, None),
    (INF, 12.28, (1.8501, 30.06)),
    (45.637, 0.0, None),
    (45.637, 5.51, (1.5928, 68.34)),  # 10
    (-38.554, 0.1, None),
    (25.737, 6.4, (1.4378, 94.52)),
    (-57.37, 0.0, None),
    (-57.37, 1.05, (1.8467, 23.79)),
    (27.554, 0.0, None),  # 15
    (27.554, 5.21, (1.4565, 90.47)),
    (-93.069, 0.1, None),
    (25.565, 10.87, (1.946, 17.94)),
    (55.337, 25.349, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12736792B2/embodiment-1")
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
