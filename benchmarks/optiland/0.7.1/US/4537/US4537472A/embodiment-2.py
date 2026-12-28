"""US4537472A/embodiment-2: microscope objective, 13 elements, 1 mm, NA 1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 2.8

ROWS = [  # radius, thickness, index
    (2.1, 1.518, 1.5927),  # 1
    (-3.782, 0.376, 1.6968),
    (1.37, 0.912, None),
    (-1.249, 1.412, 1.5213),
    (5.282, 1.606, 1.497),  # 5
    (-2.436, 0.044, None),
    (-101.671, 0.438, 1.5213),
    (3.571, 2.445, 1.43389),
    (-2.662, 0.475, 1.71852),
    (-4.798, 0.044, None),  # 10
    (4.388, 2.617, 1.43389),
    (-3.736, 0.573, 1.6445),
    (3.288, 2.416, 1.651),
    (-6.734, 0.037, None),
    (2.215, 1.15, 1.617),  # 15
    (3.358, 0.031, None),
    (1.302, 1.369, 1.883),
    (0.593, 0.248, 1.51633),
    (INF, 0.043, 1.515),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4537472A/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))
