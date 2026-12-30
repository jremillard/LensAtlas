"""Camera lens, 7 elements, 152.614 mm, f/4.4. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (34.595, 10.717, 1.7725),  # 1
    (109.667, 3.089, None),
    (-158.806, 5.266, 1.72151),
    (32.754, 3.555, None),
    (260.171, 2.054, 1.58144),  # 5
    (38.414, 8.584, 1.8061),
    (-77.985, 4.213, None),
    (INF, 4.831, None),
    (909.937, 4.916, 1.58267),
    (-35.556, 2.141, None),  # 10
    (-32.761, 4.206, 1.7725),
    (98.906, 0.263, None),
    (71.466, 6.754, 1.49831),
    (-900.379, 87.646, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4394071A/embodiment-7")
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
