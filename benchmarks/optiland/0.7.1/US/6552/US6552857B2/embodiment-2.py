"""Lens with several focus positions, 8 elements, 85 to 85.11 mm, f/2.9. Optiland 0.7.1.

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
    1: (12.46, 3.38, 39.415903),
    2: (1.0, 5.34, 48.91408),
}


def rows(d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (46.256, 5.97, 1.5924),  # 1
        (495.714, 0.1, None),
        (51.395, 4.64, 1.5924),
        (745.851, 2.92, None),
        (-202.047, 1.53, 1.6668),  # 5
        (73.641, 5.02, None),
        (-52.751, 1.2, 1.54814),
        (43.498, 8.83, None),
        (-62.61, 2.79, 1.72916),
        (-38.877, 0.39, None),  # 10
        (63.141, 6.34, 1.618),
        (-78.249, d12, None),
        (-203.119, 4.6, 1.7725),
        (-38.627, d14, None),
        (-32.341, 1.5, 1.7859),  # 15
        (742.357, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6552857B2/embodiment-2")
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
