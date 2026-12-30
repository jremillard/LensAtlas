"""Camera lens, 3 elements, 1 mm, f/4.817. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.0114, None),  # 1
    (INF, 0.0381, 1.51633),
    (INF, 0.7544, None),
    (1.5769, 0.1425, 1.713),
    (-0.6272, 0.0808, None),  # 5
    (-0.4695, 0.0629, 1.64769),
    (0.4695, 0.1078, None),
    (0.7161, 0.1677, 1.6968),
    (-0.7161, 0.1677, None),
    (INF, 0.061, 1.51633),  # 10
    (INF, 0.733475, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4930861A/example-2")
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
