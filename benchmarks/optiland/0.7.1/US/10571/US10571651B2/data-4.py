"""Camera lens, 13 elements, 51.4 to 50.98 mm, f/2.96 to 5.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d12, d24
    1: (INF, 7.61, 55.95),
    2: (35.85, 2.62, 112.14),
}


def rows(d12, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (125.429, 4.0, 1.48749),  # 1
        (220.105, 5.0, None),
        (66.423, 2.6, 1.5927),
        (24.969, 13.68, None),
        (-121.868, 2.2, 1.5927),  # 5
        (42.161, 7.58, None),
        (49.133, 9.35, 1.74951),
        (-132.218, 1.01, None),
        (79.739, 2.0, 1.65412),
        (32.861, 5.58, None),  # 10
        (37.052, 5.0, 1.85478),
        (104.972, d12, None),
        (69.664, 8.4, 1.497),
        (-27.999, 1.9, 1.8),
        (-43.373, 0.2, None),  # 15
        (39.997, 7.2, 1.618),
        (-39.997, 1.3, 1.65412),
        (31.106, 4.44, None),
        (INF, 6.53, None),
        (-23.504, 1.2, 1.95375),  # 20
        (69.428, 5.5, 1.497),
        (-23.68, 0.4, None),
        (678.216, 4.3, 2.001),
        (-53.182, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10571651B2/data-4")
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
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
