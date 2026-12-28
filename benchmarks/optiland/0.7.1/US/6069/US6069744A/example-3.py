"""US6069744A/example-3: microscope objective, 20 elements, 0.72 mm, NA 0.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.152

ROWS = [  # radius, thickness, index
    (-4.2382, 0.6747, 1.6779),  # 1
    (2.707, 1.186, 1.60342),
    (-2.7758, 0.4526, None),
    (-3.884, 0.9608, 1.883),
    (3.1922, 1.8576, None),  # 5
    (-5.6395, 1.4631, 1.74),
    (-2.223, 0.9701, 1.6779),
    (11.568, 1.4142, 1.80518),
    (-6.0551, 3.1932, None),
    (-16.367, 1.2828, 1.6445),  # 10
    (10.6834, 1.4988, None),
    (-12.3214, 0.9859, 1.7185),
    (18.3504, 3.4847, 1.43875),
    (-9.1196, 0.2174, None),
    (16.8186, 6.0075, 1.43875),  # 15
    (-10.2358, 2.6912, 1.6134),
    (-16.8332, 0.2005, None),
    (66.1818, 1.1777, 1.6134),
    (12.6854, 10.971, 1.43875),
    (-10.0304, 1.6557, 1.6134),  # 20
    (-28.0652, 0.3368, None),
    (30.3386, 5.9468, 1.43875),
    (-20.4975, 1.9449, 1.6134),
    (21.7432, 6.9297, 1.43875),
    (-23.7183, 0.1788, None),  # 25
    (27.5994, 3.9778, 1.56907),
    (-158.2936, 0.24, None),
    (13.6085, 3.5646, 1.56907),
    (27.4726, 0.3481, None),
    (8.9845, 2.9917, 1.883),  # 30
    (13.5691, 6.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US6069744A/example-3")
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
