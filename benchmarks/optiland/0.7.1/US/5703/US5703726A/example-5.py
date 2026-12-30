"""Camera lens, 5 elements, 5.36 mm, f/2.84. Optiland 0.7.1.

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
    7: (-1.692032,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-100.0, 5.0, 1.691),  # 1
    (8.17, 3.99, None),
    (-15.71, 4.0, 1.62004),
    (-9.41, 15.0, None),
    (INF, 1.59, None),  # 5
    (7.03, 3.0, 1.728),
    (-10.6549604168, 1.0, None),
    (-6.15, 1.89, 1.78206),
    (6.15, 0.84, None),
    (27.13, 2.35, 1.7998),  # 10
    (-6.25, 3.28, None),
    (INF, 3.02, 1.5443),
    (INF, 1.5, None),
    (INF, 0.76, 1.53338),
    (INF, 0.87, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5703726A/example-5")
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
