"""US8089708B2/embodiment-1: camera lens, 8 elements, 18.4 mm, f/1.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 18.4 / 1.41
HALF_FIELD = 25.195

ROWS = [  # radius, thickness, (index, Abbe number)
    (145.5187, 1.0, (1.6398, 34.47)),  # 1
    (15.4491, 5.3679, None),
    (19.0803, 4.172, (1.816, 46.62)),
    (-97.5071, 0.681, None),
    (12.5873, 2.9537, (1.883, 40.76)),  # 5
    (25.8743, 1.3636, (1.58144, 40.75)),
    (8.424, 4.1109, None),
    (INF, 3.8528, None),  # 8: stop
    (-8.4657, 0.8, (1.84666, 23.78)),
    (29.538, 3.9532, (1.6968, 55.53)),  # 10
    (-12.2593, 0.2, None),
    (-5668.6643, 2.871, (1.883, 40.76)),
    (-25.4387, 0.2, None),
    (30.3775, 3.0034, (1.883, 40.76)),
    (-352.0344, 7.5, None),  # 15
    (INF, 1.0, (1.5168, 64.1)),
    (INF, 1.5, None),
    (INF, 1.87, (1.5168, 64.1)),
    (INF, 0.4, None),
    (INF, 0.7, (1.5168, 64.1)),  # 20
    (INF, 0.5, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8089708B2/embodiment-1")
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
