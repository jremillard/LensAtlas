"""Light, compact lens for a digital camera, 33.4 mm, f/0.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K
    1: (-0.4562032,),
    6: (-2.897021,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (22.81299, 12.96409, 1.55232),  # 1
    (-66.62921, 0.4783454, None),
    (-58.04508, 0.7271603, 1.71736),
    (750.8621, 1.210387, None),
    (INF, 8.921799, None),  # 5
    (40.10207, 0.9818026, 1.71736),
    (12.00049, 13.44143, 1.744),
    (-91.26881, 6.413307, None),
    (-12.6565, 3.257546, 1.744),
    (-32.03257, 1.012579, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7075736B1/table-1")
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
