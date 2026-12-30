"""Camera lens, 42 elements, 14.36 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.72  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (INF, 0.0, None),
    (24.8, 2.0, 1.883),
    (5.4, 2.1331, None),
    (-8.8, 14.84, 1.8042),  # 5
    (8.8, 0.02, 1.5673),
    (8.8, 7.88, 1.8467),
    (-27.4, 0.6, None),
    (14.02, 19.64, 1.5688),
    (-7.72, 0.02, 1.5673),  # 10
    (-7.72, 2.0, 1.8467),
    (-18.72, 0.3404, None),
    (38.4, 15.22, 1.8467),
    (8.0, 0.02, 1.5673),
    (8.0, 6.62, 1.497),  # 15
    (-52.0, 0.4213, None),
    (34.8, 5.72, 1.8467),
    (-43.5, 4.0008, None),
    (INF, 0.0, None),
    (INF, 4.0153, None),  # 20
    (37.66, 20.0, 1.9229),
    (-37.66, 0.4, None),
    (-51.2, 29.02, 1.9037),
    (11.752, 0.02, 1.5673),
    (11.752, 6.38, 1.8042),  # 25
    (-19.08, 1.5443, None),
    (-13.26, 2.04, 1.699),
    (11.752, 0.02, 1.5673),
    (11.752, 6.5, 1.744),
    (-21.6, 0.4, None),  # 30
    (INF, 0.0, None),
    (INF, 0.4, None),
    (21.6, 6.5, 1.744),
    (-11.752, 0.02, 1.5673),
    (-11.752, 2.04, 1.699),  # 35
    (13.26, 1.5443, None),
    (19.08, 6.38, 1.8042),
    (-11.752, 0.02, 1.5673),
    (-11.752, 29.02, 1.9037),
    (51.2, 0.4, None),  # 40
    (37.66, 20.0, 1.9229),
    (-37.66, 4.0153, None),
    (INF, 0.0, None),
    (INF, 4.0, None),
    (38.26, 5.38, 1.8061),  # 45
    (-261.4, 0.4, None),
    (9.18, 4.1, 1.9229),
    (7.0, 1.7817, None),
    (-33.67, 8.84, 1.8467),
    (8.0, 0.02, 1.5673),  # 50
    (8.0, 6.96, 1.8042),
    (-17.26, 13.2422, None),
    (-118.2, 6.5, 1.8052),
    (-7.06, 0.02, 1.5673),
    (-7.06, 2.04, 1.834),  # 55
    (-19.22, 0.6, None),
    (14.26, 8.72, 1.9229),
    (8.0, 2.6423, None),
    (-8.96, 4.0, 1.497),
    (-14.74, 0.6, None),  # 60
    (INF, 0.5, 1.9108),
    (INF, 2.0, None),
    (INF, 0.0, None),
    (INF, 2.0, None),
    (16.7862, 2.979, 1.883),  # 65
    (-573.7461, 3.1604, None),
    (-31.844, 1.0, 1.8052),
    (16.0133, 2.6152, None),
    (78.6384, 2.9264, 1.8042),
    (-23.1721, 3.5681, None),  # 70
    (-16.5, 3.0377, 1.8467),
    (-12.8019, 1.4321, None),
    (-12.2122, 1.0, 1.5673),
    (56.2537, 10.9906, None),
    (73.6545, 3.4246, 1.497),  # 75
    (-62.1419, 0.2, None),
    (34.1978, 3.6211, 1.497),
    (INF, 11.0, None),
    (INF, 4.2, 1.5168),
    (INF, 1.0, None),  # 80
    (INF, 0.049925, None),  # 81
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10921571B2/table-15")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
