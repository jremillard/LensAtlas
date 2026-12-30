"""Camera lens, 32 elements, 13.827 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.69  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (INF, 0.0, None),
    (12.4, 1.0, 1.883),
    (2.7, 1.0665, None),
    (-4.4, 7.43, 1.8042),  # 5
    (4.4, 3.94, 1.8467),
    (-13.7, 0.3, None),
    (7.01, 9.83, 1.5688),
    (-3.86, 1.0, 1.8467),
    (-9.36, 0.1702, None),  # 10
    (19.2, 7.62, 1.8467),
    (4.0, 3.31, 1.497),
    (-26.0, 0.2107, None),
    (17.4, 2.86, 1.8467),
    (-21.75, 2.0004, None),  # 15
    (INF, 0.0, None),
    (INF, 2.0076, None),
    (18.83, 10.0, 1.9229),
    (-18.83, 0.2, None),
    (-25.6, 14.52, 1.9037),  # 20
    (5.876, 3.19, 1.8042),
    (-9.54, 0.7721, None),
    (-6.63, 1.02, 1.6989),
    (5.876, 3.26, 1.744),
    (-10.8, 0.2, None),  # 25
    (INF, 0.0, None),
    (INF, 0.2, None),
    (10.8, 3.26, 1.744),
    (-5.876, 1.02, 1.6989),
    (6.63, 0.7721, None),  # 30
    (9.54, 3.19, 1.8042),
    (-5.876, 14.52, 1.9037),
    (25.6, 0.2, None),
    (18.83, 10.0, 1.9229),
    (-18.83, 2.0076, None),  # 35
    (INF, 0.0, None),
    (INF, 2.0, None),
    (19.13, 2.69, 1.8061),
    (-130.7, 0.2, None),
    (4.59, 2.05, 1.9229),  # 40
    (3.5, 0.8908, None),
    (-16.835, 4.43, 1.8467),
    (4.0, 3.48, 1.8042),
    (-8.63, 6.6211, None),
    (-59.1, 3.26, 1.8052),  # 45
    (-3.53, 1.02, 1.834),
    (-9.61, 0.3, None),
    (7.13, 4.36, 1.9229),
    (4.0, 1.3212, None),
    (-4.48, 2.0, 1.497),  # 50
    (-7.37, 0.3, None),
    (INF, 0.5, 1.9108),
    (INF, 1.0, None),
    (INF, 0.0, None),
    (INF, 1.0, None),  # 55
    (19.54, 1.77, 1.883),
    (INF, 5.1949, None),
    (-24.73, 0.7, 1.8052),
    (24.73, 0.8667, None),
    (-27.7, 1.92, 1.8042),  # 60
    (-16.835, 10.1954, None),
    (42.33, 3.73, 1.497),
    (-25.61, 3.1095, None),
    (-24.4, 1.0, 1.6034),
    (24.4, 4.8439, None),  # 65
    (33.3, 3.25, 2.0007),
    (-385.4, 11.0, None),
    (INF, 4.2, 1.5168),
    (INF, 1.0, None),
    (INF, -0.459506, None),  # 70
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10921571B2/table-1")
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
