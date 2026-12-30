"""Camera lens, 10 elements, 34.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-160.0, 1.5, 1.782),  # 1
    (35.7, 4.0, None),
    (20.0, 1.5, 1.492),
    (24.7, 4.5, None),
    (508.0, 4.0, 1.492),  # 5
    (-33.6, 0.1, None),
    (31.0, 4.0, 1.492),
    (-155.6, 26.38, None),
    (-52.76, 1.0, 1.492),
    (31.7, 2.0, None),  # 10
    (INF, 1.0, 1.492),
    (48.0, 2.0, None),
    (INF, 5.0, 1.569),
    (INF, 1.8, None),
    (INF, 2.5, None),  # 15
    (10.98, 4.3, 1.72),
    (-87.36, 0.94, None),
    (-22.2, 4.77, 1.728),
    (8.3, 1.48, None),
    (16.2, 2.9, 1.72),  # 20
    (-16.2, 12.906, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4174153A/table-e-extended")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
