"""Lens with several focus positions, 8 elements, 120 to 119.39 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d14, d16
    1: (12.75, 4.52, 57.51385),
    2: (1.0, 7.7, 66.050367),
}


def rows(d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (66.654, 7.07, 1.48497),  # 1
        (263.545, 0.1, None),
        (63.484, 8.5, 1.5924),
        (-235.927, 2.86, None),
        (-131.03, 2.0, 1.62247),  # 5
        (80.351, 15.19, None),
        (-50.758, 2.0, 1.53077),
        (92.864, 4.38, None),
        (-77.452, 4.7, 1.56907),
        (-39.789, 0.1, None),  # 10
        (88.387, 7.72, 1.7725),
        (-136.937, d12, None),
        (-164.836, 7.86, 1.58144),
        (-44.945, d14, None),
        (-39.356, 2.0, 1.65016),  # 15
        (1734.7, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6552857B2/embodiment-5")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
