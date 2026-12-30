"""Camera lens, 6 elements, 100 mm, f/4.1. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (37.4069, 9.1537, 1.7725),  # 1
    (77.8635, 4.8311, None),
    (-139.4859, 2.5427, 1.78472),
    (63.3084, 7.292, None),
    (71.2355, 10.0027, 1.80618),  # 5
    (-123.5363, 3.006, None),
    (INF, 19.8094, None),
    (-22.656, 2.5427, 1.50137),
    (-34.1279, 3.3991, None),
    (-689.4165, 5.6604, 1.7725),  # 10
    (-52.1041, 7.285, None),
    (-56.2962, 8.6048, 1.64769),
    (-36114.2955, 33.888021, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4653870A/embodiment-1-with-auxiliary-lens-group")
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
