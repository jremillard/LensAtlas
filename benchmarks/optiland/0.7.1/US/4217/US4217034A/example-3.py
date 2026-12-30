"""Camera lens, 8 elements, 100 mm, f/2.5. Optiland 0.7.1.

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
    (316.47, 11.04, 1.65844),  # 1
    (1393.72, 0.41, None),
    (92.85, 4.88, 1.65844),
    (46.25, 22.9, None),
    (138.89, 7.4, 1.64),  # 5
    (47.03, 14.92, None),
    (121.6, 35.15, 1.80518),
    (-336.11, 13.02, None),
    (650.28, 16.78, 1.64),
    (-73.21, 0.57, None),  # 10
    (-105.18, 9.64, 1.80518),
    (138.91, 10.46, None),
    (-434.58, 14.61, 1.64),
    (-80.36, 0.41, None),
    (-640.54, 14.12, 1.64),  # 15
    (-115.37, 162.762913, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4217034A/example-3")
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
