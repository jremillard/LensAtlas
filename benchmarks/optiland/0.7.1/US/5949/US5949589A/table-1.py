"""Camera lens, 10 elements, 1 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.233, 0.327, 1.7725),  # 1
    (5.706, 0.008, None),
    (1.522, 0.174, 1.834),
    (0.958, 0.181, None),
    (1.678, 0.121, 1.834),  # 5
    (0.72, 0.226, None),
    (3.029, 0.102, 1.835),
    (0.923, 0.308, None),
    (3.748, 0.341, 1.69895),
    (-2.877, 0.391, None),  # 10
    (-6.458, 0.537, 1.5168),
    (-1.096, 1.458, None),
    (-2.238, 0.333, 1.5168),
    (-0.736, 0.121, 1.84666),
    (-1.661, 0.063, None),  # 15
    (-22.733, 0.294, 1.58913),
    (-1.724, 0.008, None),
    (2.785, 0.26, 1.72),
    (982.874, 0.712, None),
    (INF, 1.345, 1.5168),  # 20
    (INF, -0.001187, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5949589A/table-1")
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
