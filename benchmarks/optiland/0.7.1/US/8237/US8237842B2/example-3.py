"""US8237842B2/example-3: wide-angle lens, 6 elements, 10 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 10 / 2
HALF_FIELD = 75.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (48.96976, 5.27549, (1.882997, 40.766)),  # 1
    (20.27548, 11.03457, None),
    (INF, 4.39624, (1.5168, 64.103)),
    (12.0589, 9.67174, None),
    (46.09022, 13.62836, (1.92286, 20.881)),  # 5
    (-46.09022, 2.63775, None),
    (INF, 2.85756, None),  # 7: stop
    (INF, 3.95662, (1.945944, 17.984)),
    (15.2154, 15.38685, (1.712995, 53.868)),
    (-27.6027, 0.43962, None),  # 10
    (34.72989, 10.99061, (1.882997, 40.766)),
    (INF, 18.57039, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8237842B2/example-3")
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
