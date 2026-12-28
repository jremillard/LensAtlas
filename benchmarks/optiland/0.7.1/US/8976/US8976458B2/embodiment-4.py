"""US8976458B2/embodiment-4: telephoto lens, 15 elements, 146.214 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 146.214 / 2.91
HALF_FIELD = 4.2187

ROWS = [  # radius, thickness, (index, Abbe number)
    (50.9771, 6.2941, (1.84666, 23.8)),  # 1
    (141.5596, 12.794, None),
    (51.5399, 4.2699, (1.497, 81.6)),
    (131.3754, 0.2, None),
    (33.0663, 7.086, (1.497, 81.6)),  # 5
    (14424.7905, 1.6, (2.00069, 25.5)),
    (27.845, 5.8271, None),
    (41.8865, 3.2865, (1.59349, 67)),
    (212.4186, 2.0, None),
    (120.5972, 1.05, (1.7725, 49.6)),  # 10
    (43.1649, 14.1607, None),
    (INF, 2.0, None),  # 12: stop
    (40.6911, 4.4295, (1.8042, 46.5)),
    (-26.1972, 1.0, (1.78472, 25.7)),
    (20.1466, 2.8135, None),  # 15
    (35.0753, 2.7552, (1.883, 40.8)),
    (-159.3937, 2.2604, None),
    (-64.8432, 1.2, (1.92286, 20.9)),
    (15.9692, 10.0245, (1.84666, 23.8)),
    (-16.174, 0.8, (1.8042, 46.5)),  # 20
    (34.3622, 5.2604, None),
    (2369.5961, 2.8468, (1.84666, 23.8)),
    (-23.3797, 1.0, (1.48749, 70.4)),
    (-104.0268, 11.9632, None),
    (-24.7194, 1.8369, (1.48749, 70.4)),  # 25
    (-18.4664, 29.7992, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8976458B2/embodiment-4")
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
