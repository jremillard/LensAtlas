"""Headset eyepiece, 7 elements, 18.43 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.92  # no value depends on it

ASPHERES = {  # surface: K
    3: (-6.146571,),
    4: (-1238.406,),
    5: (250.3185,),
    6: (-3.498216,),
    7: (2222.581,),
    8: (-816.3275,),
    9: (-303.324,),
    10: (-1.952561,),
    11: (35.5017,),
    12: (-100.3201,),
    13: (-3.264508,),
    14: (-1.740125,),
    15: (-2.969822,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 15.8, None),  # 1
    (INF, 3.407723, 1.7433),
    (-14.87849, 0.12, None),
    (22076.84, 6.088057, 1.7433),
    (-260.0417, 2.800673, None),  # 5
    (-7.735551, 2.726589, 1.6422),
    (768.164, 0.13, None),
    (-114.8729, 2.1, 1.63973),
    (107.0679, 0.12, None),
    (17.04604, 9.0, 1.81),  # 10
    (-106.709, 0.12, None),
    (53.23379, 2.0, 1.6422),
    (46.53978, 0.12, None),
    (8.003615, 4.562981, 1.81),
    (10.86173, 5.874754, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12270986B1/embodiment-1")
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
