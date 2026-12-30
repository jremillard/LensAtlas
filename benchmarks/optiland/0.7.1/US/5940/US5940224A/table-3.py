"""Lens for a wide band infrared camera, 5 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K
    1: (-0.126163,),
    7: (-0.628128,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (104.84783, 28.3, 2.25231),  # 1
    (605.71641, 5.507107, None),
    (5790.06711, 10.0, 2.5142),
    (197.77724, 7.099669, None),
    (134.42742, 10.0, 1.675088),  # 5
    (97.19013, 45.264695, None),
    (81.69827, 10.0, 2.25231),
    (112.88156, 9.057795, None),
    (99.68424, 9.0, 2.25231),
    (334.80216, 5.810309, None),  # 10
    (INF, 3.0, 2.25231),
    (INF, 4.0, None),
    (INF, 3.0, 2.25231),
    (INF, 3.9, None),
    (INF, 19.1, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5940224A/table-3")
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
