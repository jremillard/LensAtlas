"""Infrared fisheye lens that sees 270 degrees, f/1, 8 to 12 um. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K
    3: (3.326,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (42.777, 1.305, 4.00431),  # 1
    (25.969, 63.514, None),
    (-34.17, 1.566, 4.00431),
    (-41.214, 21.08, None),
    (-48.139, 1.827, 4.00431),  # 5
    (-36.454, 0.052, None),
    (24.532, 1.827, 4.00431),
    (35.388, 3.654, None),
    (INF, 15.249, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5502592A/table-i")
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
