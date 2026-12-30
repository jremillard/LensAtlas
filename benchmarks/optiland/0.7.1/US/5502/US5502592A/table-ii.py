"""Infrared fisheye lens that sees 270 degrees, f/1, 3.5 to 5 um. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K
    3: (4.856,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (54.502, 1.376, 3.4253),  # 1
    (29.981, 74.757, None),
    (-37.647, 1.651, 3.4253),
    (-46.232, 20.952, None),
    (-53.021, 1.926, 3.4253),  # 5
    (-35.011, 0.055, None),
    (21.091, 1.926, 3.4253),
    (30.014, 3.963, None),
    (INF, 13.999, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5502592A/table-ii")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
