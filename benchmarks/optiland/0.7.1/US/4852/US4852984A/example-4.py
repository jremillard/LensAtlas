"""Camera lens, 11 elements, 100 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (162.85, 9.95, 1.60311),  # 1
    (-481.46, 0.19, None),
    (69.84, 8.71, 1.6968),
    (183.45, 0.19, None),
    (57.27, 11.19, 1.744),  # 5
    (141.91, 1.24, None),
    (202.94, 1.87, 1.78472),
    (43.52, 9.08, None),
    (359.82, 6.22, 1.834),
    (-124.35, 1.87, 1.6968),  # 10
    (303.48, 3.73, None),
    (-215.52, 1.87, 1.6172),
    (51.69, 24.25, None),
    (-45.96, 2.49, 1.78472),
    (-621.79, 7.46, 1.7725),  # 15
    (-62.39, 0.25, None),
    (-443.75, 5.19, 1.7859),
    (-79.47, 0.25, None),
    (71.66, 6.95, 1.6968),
    (-554.43, 47.730889, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4852984A/example-4")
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
