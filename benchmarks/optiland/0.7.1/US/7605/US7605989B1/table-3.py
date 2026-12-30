"""Folded phone camera lens with a prism and a micromirror focus, f/2.8, embodiment 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4  # not given in the patent
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K
    1: (2.31123,),
    3: (-4.53878,),
    4: (-4.21298,),
    5: (-2.48441,),
    6: (-1.19719,),
    7: (-2.10327,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1.93102, 0.3902, 1.53199),  # 1
    (INF, 0.48775, 1.53199),
    (-0.42744, 0.04762, None),
    (0.49031, 0.18171, 1.73534),
    (0.21264, 0.08061, None),  # 5
    (1.14783, 0.29265, 1.5258),
    (-0.63617, 0.35118, None),
    (INF, 0.3902, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7605989B1/table-3")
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
