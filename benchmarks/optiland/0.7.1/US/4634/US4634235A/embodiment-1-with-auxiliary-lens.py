"""Camera lens, 7 elements, 31 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (13.076, 4.7, 1.7725),  # 1
    (30.453, 1.04, None),
    (-100.559, 1.6, 1.72825),
    (12.817, 2.07, None),
    (34.892, 2.6, 1.834),  # 5
    (-48.24, 0.5, None),
    (43.695, 1.3, 1.8061),
    (-67.114, 0.586, None),
    (-14.836, 0.9, 1.5934),
    (87.979, 0.124, None),  # 10
    (312.4, 2.22, 1.7725),
    (-17.244, 0.1, None),
    (40.175, 1.0, 1.5934),
    (18.415, 20.6, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4634235A/embodiment-1-with-auxiliary-lens")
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
