"""US12736792B2/embodiment-2: microscope objective, 9 elements, 21.015 mm, f/2.627. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 21.015 / 2.627
HALF_FIELD = 4.11

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -6.858, None),  # 1: stop
    (-16.029, 1.05, (1.618, 63.41)),
    (39.132, 0.0, None),
    (39.132, 3.4, (2.0007, 25.43)),
    (-114.358, 4.013, None),  # 5
    (-31.449, 14.03, (1.883, 40.85)),
    (-29.649, 0.099, None),
    (149.315, 12.28, (1.8501, 30.06)),
    (37.631, 0.0, None),
    (37.631, 5.51, (1.5928, 68.34)),  # 10
    (-44.934, 0.098, None),
    (24.69, 6.4, (1.4378, 94.52)),
    (-56.137, 0.0, None),
    (-56.137, 1.05, (1.8467, 23.79)),
    (25.271, 0.0, None),  # 15
    (25.271, 5.21, (1.4565, 90.47)),
    (-69.875, 4.544, None),
    (18.849, 10.87, (1.946, 17.94)),
    (23.037, 16.401, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12736792B2/embodiment-2")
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
