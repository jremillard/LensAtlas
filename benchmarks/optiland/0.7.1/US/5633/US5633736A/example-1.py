"""Scan lens for a laser printer on film, 26.92 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 2.0, 1.51509),  # 1
    (INF, 7.229, None),
    (-24.5755, 2.81, 1.49949),
    (1212.26, 6.334, 1.83951),
    (372.272, 7.222, None),  # 5
    (-205.807, 13.5, 1.83951),
    (-54.4437, 1.0, None),
    (255.486, 14.321, 1.83951),
    (-96.7395, 1.0, None),
    (55.2834, 13.792, 1.83951),  # 10
    (86.0143, 1.0, None),
    (34.7582, 9.74, 1.83951),
    (50.4295, 3.0, None),
    (50.7879, 15.0, 1.83951),
    (15.043, 5.757, None),  # 15
    (17.8527, 3.768, 1.83951),
    (76.2142, 4.0461, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5633736A/example-1")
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
