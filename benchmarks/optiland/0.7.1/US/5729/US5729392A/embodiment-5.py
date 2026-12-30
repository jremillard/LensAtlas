"""Zoom lens, embodiment 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (7.5849, 7.9909),
    2: (2.1, 35.522),
}


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (12.24585, 1.6, 1.61293),  # 1
        (35.22768, 0.6728, None),
        (-13.00177, 1.4684, 1.8061),
        (11.32046, 4.0, 1.48749),
        (-11.86918, 0.8588, None),  # 5
        (26.95237, 1.85, 1.58913),
        (-16.97195, 1.2, None),
        (INF, d8, None),
        (-25.12827, 2.1, 1.8061),
        (-12.19576, 1.4708, None),  # 10
        (-11.97528, 0.88, 1.7859),
        (-106.9422, 2.8122, None),
        (-9.29281, 0.88, 1.7433),
        (-17.6334, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5729392A/embodiment-5")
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
