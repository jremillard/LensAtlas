"""Lens with several focus positions, 8 elements, 85 to 84.78 mm, f/2.9. Optiland 0.7.1.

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
    1: (5.98, 4.98, 39.97842),
    2: (1.04, 6.74, 43.167838),
}


def rows(d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (42.478, 5.0, 1.5924),  # 1
        (164.267, 0.1, None),
        (36.618, 5.11, 1.5924),
        (665.712, 0.8, None),
        (174.296, 1.5, 1.6668),  # 5
        (54.801, 5.45, None),
        (-52.405, 1.2, 1.57501),
        (32.552, 8.57, None),
        (-48.596, 3.12, 1.72916),
        (-34.699, 1.0, None),  # 10
        (55.943, 5.8, 1.618),
        (-79.969, d12, None),
        (-71.42, 4.5, 1.65016),
        (-33.466, d14, None),
        (-29.218, 1.5, 1.7859),  # 15
        (-167.924, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6552857B2/embodiment-4")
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
