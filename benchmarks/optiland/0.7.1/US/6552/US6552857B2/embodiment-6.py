"""Lens with several focus positions, 8 elements, 119.2 to 120 mm, f/2.9. Optiland 0.7.1.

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
    1: (18.09, 3.13, 57.01),
    2: (2.94, 5.76, 69.53),
}


def rows(d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (68.465, 7.36, 1.48497),  # 1
        (-1274.2, 0.1, None),
        (44.736, 7.13, 1.56907),
        (228.248, 1.98, None),
        (-14530.447, 2.0, 1.59551),  # 5
        (45.865, 16.65, None),
        (-58.149, 2.0, 1.5569),
        (64.115, 4.27, None),
        (-64.665, 3.02, 1.7725),
        (-47.726, 0.1, None),  # 10
        (69.77, 7.17, 1.618),
        (-76.074, d12, None),
        (-86.793, 5.3, 1.6968),
        (-38.312, d14, None),
        (-33.707, 2.0, 1.57135),  # 15
        (-247.683, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6552857B2/embodiment-6")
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
