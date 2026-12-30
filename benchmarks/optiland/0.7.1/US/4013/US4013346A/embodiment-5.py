"""Enlarging lens, 9 elements, 100 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (87.791, 7.908, 1.6516),  # 1
    (232.55, 0.659, None),
    (34.433, 7.908, 1.6516),
    (79.84, 0.198, None),
    (45.657, 6.59, 1.5687),  # 5
    (82.021, 2.636, 1.74),
    (51.276, 0.33, None),
    (31.693, 2.636, 1.8074),
    (19.913, 22.406, None),
    (-17.122, 2.636, 1.7495),  # 10
    (-46.428, 3.954, 1.6516),
    (-30.653, 0.198, None),
    (-55.529, 6.59, 1.64),
    (-29.462, 0.198, None),
    (-82.255, 7.908, 1.64),  # 15
    (-41.944, 44.47492, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4013346A/embodiment-5")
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
out["f_I"] = focal_length(build(ROWS[0:9]))
out["f_II"] = focal_length(build(ROWS[9:16]))
print(json.dumps(out))
