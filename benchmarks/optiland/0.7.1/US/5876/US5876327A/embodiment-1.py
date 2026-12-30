"""Camera lens for endoscopes, 5 elements, 18.899 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.94  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 1.05, 1.51633),  # 1
    (INF, 9.8, 1.7725),
    (INF, 1.0, 1.56384),
    (989.0, 1.0, None),
    (INF, 1.0, None),  # 5
    (25.36, 3.0, 1.72916),
    (-25.92, 2.0, None),
    (-10.8433, 2.0, 1.7552),
    (15.7979, 1.7, None),
    (-133.5447, 3.0, 1.762),  # 10
    (-16.7274, 2.0394, None),
    (131.7501, 2.9674, 1.72916),
    (-14.4628, 14.0, None),
    (INF, 3.08, 1.54814),
    (INF, 0.05, None),  # 15
    (INF, 1.6, 1.514),
    (INF, 1.0, None),
    (INF, 0.75, 1.51633),
    (INF, 0.96, None),
    (INF, -0.478638, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5876327A/embodiment-1")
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
out["f_front"] = focal_length(build(ROWS[5:11]))
out["f_focus"] = focal_length(build(ROWS[11:13]))
print(json.dumps(out))
