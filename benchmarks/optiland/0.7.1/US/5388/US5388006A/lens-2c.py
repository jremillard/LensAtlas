"""Telephoto lens, 12 elements, 786.7855 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 21
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (166.107, 23.45, 1.55994),  # 1
    (-588.577, 32.55, None),
    (-342.012, 6.38, 1.79015),
    (170.218, 1.9, None),
    (152.613, 15.45, 1.48747),  # 5
    (-6433.0, 12.85, None),
    (148.127, 12.5, 1.55994),
    (467.06, 86.0, None),
    (-203.267, 5.04, 1.8108),
    (160.078, 8.0, 1.72311),  # 10
    (-458.164, 34.53, None),
    (112.2958, 9.5, 1.55994),
    (-105.8954, 4.0, 1.6903),
    (-2478.4294, 7.55, None),
    (324.7061, 3.5, 1.79226),  # 15
    (67.7551, 3.9, None),
    (114.069, 6.5, 1.65222),
    (-101.3863, 14.4414, None),
    (-78.2341, 2.89, 1.79226),
    (118.0829, 7.1502, None),  # 20
    (INF, 3.93, None),
    (72.0822, 4.5, 1.76847),
    (105.9097, 169.97, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5388006A/lens-2c")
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
