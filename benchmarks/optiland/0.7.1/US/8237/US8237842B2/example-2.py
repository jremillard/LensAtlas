"""US8237842B2/example-2: wide-angle lens, 7 elements, 10 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 10 / 2
HALF_FIELD = 75.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (65.09584, 5.2174, (1.863679, 40.806)),  # 1
    (21.47854, 12.95977, None),
    (34.1216, 4.34783, (1.706687, 50.346)),
    (12.27371, 9.04696, None),
    (44.71569, 12.17392, (1.904013, 17.984)),  # 5
    (-29.53316, 5.2174, (1.508839, 64.199)),
    (177.83059, 0.43478, None),
    (INF, 2.17392, None),  # 8: stop
    (-498.34767, 4.34783, (1.904013, 17.984)),
    (13.5304, 13.52147, (1.79993, 46.57)),  # 10
    (-28.75281, 0.86957, None),
    (32.05316, 8.69566, (1.863679, 40.806)),
    (566.27068, 19.68928, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8237842B2/example-2")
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
