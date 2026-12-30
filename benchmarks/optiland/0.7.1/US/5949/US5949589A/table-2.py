"""Camera lens, 10 elements, 1 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.524, 0.3, 1.70154),  # 1
    (7.266, 0.008, None),
    (1.679, 0.175, 1.76182),
    (0.961, 0.21, None),
    (1.995, 0.121, 1.72342),  # 5
    (0.856, 0.217, None),
    (5.909, 0.102, 1.72342),
    (0.947, 0.343, None),
    (12.955, 0.272, 1.84666),
    (-2.902, 0.393, None),  # 10
    (18.44, 0.786, 1.48749),
    (-1.195, 1.569, None),
    (-2.378, 0.346, 1.48749),
    (-0.743, 0.121, 1.84666),
    (-1.643, 0.081, None),  # 15
    (-5.33, 0.259, 1.62299),
    (-1.731, 0.008, None),
    (2.849, 0.285, 1.62299),
    (-6.493, 0.699, None),
    (INF, 1.345, 1.5168),  # 20
    (INF, 0.0009152899, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5949589A/table-2")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_1R"] = focal_length(build(ROWS[8:10]))
print(json.dumps(out))
