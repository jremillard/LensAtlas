"""Camera lens, 8 elements, 94 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d12
    1: (INF, 1.51),
    2: (4782.42, 3.7),
    3: (564.547, 22.91),
}


def rows(d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (69.89, 7.17, 1.83481),  # 1
        (359.652, 0.2, None),
        (36.877, 10.52, 1.497),
        (146.632, 3.69, None),
        (252.8, 10.84, 1.74077),  # 5
        (23.619, 6.91, None),
        (INF, 6.81, None),
        (-35.097, 2.2, 1.62588),
        (41.875, 7.31, 1.804),
        (-60.665, 0.2, None),  # 10
        (191.993, 4.12, 1.80518),
        (-117.826, d12, None),
        (79.48, 2.4, 1.71736),
        (47.981, 6.74, None),
        (63.584, 4.45, 1.53172),  # 15
        (982.252, 39.92, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6549343B2/embodiment-1")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
print(json.dumps(out))
