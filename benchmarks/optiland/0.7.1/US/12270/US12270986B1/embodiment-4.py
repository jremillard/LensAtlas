"""Headset eyepiece, 7 elements, 14.42 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.72  # no value depends on it

ASPHERES = {  # surface: K
    3: (-6.146571,),
    4: (599.5886,),
    5: (234.969,),
    6: (-4.917852,),
    7: (599.5992,),
    8: (-251.0632,),
    9: (-115.0723,),
    10: (-1.590163,),
    11: (34.19842,),
    12: (-22.22202,),
    13: (-3.16313,),
    14: (-1.299423,),
    15: (-2.95842,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 12.0, None),  # 1
    (INF, 3.519229, 1.816),
    (-14.87849, -0.04351009, None),
    (-13359.92, 5.091264, 1.7725),
    (-220.8773, 1.904114, None),  # 5
    (-9.924054, 1.979959, 1.66059),
    (380.5623, 0.5033695, None),
    (-256.5127, 1.873974, 1.6328),
    (67.84433, 0.4999981, None),
    (17.19303, 8.190154, 1.72916),  # 10
    (-102.932, 0.4875132, None),
    (25.32451, 2.051925, 2.0017),
    (25.23753, 0.473796, None),
    (9.059042, 6.5858, 1.883),
    (12.60061, 2.57945, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12270986B1/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            extra = {"conic": ASPHERES[i][0]}
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
