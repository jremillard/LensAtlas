"""Camera lens, 11 elements, 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (290.19, 14.8, 1.6935),  # 1
    (841.69, 0.4, None),
    (100.56, 6.62, 1.5168),
    (45.81, 21.28, None),
    (126.62, 8.7, 1.5407),  # 5
    (60.06, 14.98, None),
    (991.75, 47.57, 1.8052),
    (-351.42, 10.72, None),
    (166.45, 9.0, 1.8052),
    (225.67, 10.95, None),  # 10
    (376.58, 18.23, 1.7885),
    (-110.0, 0.99, None),
    (-165.82, 7.38, 1.8052),
    (145.53, 7.6, None),
    (-370.93, 4.46, 1.8052),  # 15
    (-2975.77, 11.22, 1.6968),
    (-128.75, 0.4, None),
    (-272.25, 8.0, 1.6968),
    (-142.07, 0.4, None),
    (8405.48, 11.5, 1.6968),  # 20
    (-192.61, 151.784732, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4382662A/embodiment-3")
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
