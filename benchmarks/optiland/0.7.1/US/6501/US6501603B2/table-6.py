"""US6501603B2/table-6: microscope objective, 18 elements, 1.8 mm, NA 1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 5.04

ROWS = [  # radius, thickness, index
    (6.1432, 2.0815, 1.74),  # 1
    (-25.6852, 2.7364, 1.58313),
    (3.3003, 1.7, None),
    (-3.4169, 1.1608, 1.6445),
    (35.4066, 5.3014, 1.43875),  # 5
    (-18.5765, 0.1, None),
    (-31.3695, 2.0, 1.43875),
    (-6.9152, 0.1, None),
    (59.3093, 3.0, 1.56907),
    (-4.4863, 2.3354, 1.52944),  # 10
    (8.0724, 1.9, None),
    (-10.3437, 2.5528, 1.52944),
    (9.836, 2.4489, 1.497),
    (-12.8901, 0.14, None),
    (31.573, 6.8471, 1.497),  # 15
    (-5.3255, 1.5345, 1.6445),
    (-39.3953, 0.2, None),
    (15.3028, 5.3317, 1.43875),
    (-10.9749, 1.3099, 1.6134),
    (13.6649, 6.5, 1.497),  # 20
    (-12.811, 0.1, None),
    (16.5586, 2.5, 1.497),
    (236.7024, 0.14, None),
    (10.5617, 2.8793, 1.56907),
    (20.3414, 0.14, None),  # 25
    (4.1722, 5.5029, 1.883),
    (1.9941, 0.25, 1.51633),
    (INF, 0.14, 1.515),
    (INF, 0.17, 1.521),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US6501603B2/table-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """From the last surface before the image plane."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
