"""Camera lens, 5 elements, 5.4 mm, f/2.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K
    7: (-5.385944,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.73, 1.5, 1.5168),  # 1
    (5.29, 3.72, None),
    (-8.77, 4.0, 1.6968),
    (-8.5, 11.85, None),
    (INF, 1.55, None),  # 5
    (6.25, 3.0, 1.728),
    (-9.2753193029, 1.0, None),
    (-5.94, 1.76, 1.80518),
    (5.94, 0.85, None),
    (19.7, 1.93, 1.7725),  # 10
    (-6.2, 1.61, None),
    (INF, 3.02, 1.5443),
    (INF, 1.5, None),
    (INF, 0.76, 1.53338),
    (INF, 0.74, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5703726A/example-7")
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
out["bf_glassfree"] = None  # this program cannot calculate it
print(json.dumps(out))
