"""Headset eyepiece, 7 elements, 23.53 mm. Optiland 0.7.1.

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

ASPHERES = {  # surface: K
    3: (-6.142025,),
    4: (-600.0,),
    5: (219.7358,),
    6: (-7.413937,),
    7: (475.887,),
    8: (-242.9395,),
    9: (50.14229,),
    10: (-1.210546,),
    11: (48.83982,),
    12: (-86.68603,),
    13: (600.0,),
    14: (-2.765948,),
    15: (-4.414588,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 12.8, None),  # 1
    (INF, 3.885466, 1.69385),
    (-16.45194, 0.6670202, None),
    (-747.332, 6.341151, 1.6779),
    (-225.4723, 2.89298, None),  # 5
    (-13.52536, 2.439331, 1.6422),
    (548.7992, 1.523476, None),
    (-399.6486, 2.150289, 1.63973),
    (130.5086, 0.8724883, None),
    (26.39314, 6.178573, 1.69384),  # 10
    (-96.75791, 0.5660111, None),
    (54.70553, 3.591928, 1.7555),
    (-889.8934, 0.4919027, None),
    (8.805296, 4.562981, 1.6779),
    (6.59979, 5.690173, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12270986B1/embodiment-2")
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
