"""Illumination lens of a liquid crystal projector, relay with Fresnel lens, 6 elements. Optiland 0.7.1.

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
    13: (-0.522915,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-32.69262, 6.85, 1.51633),  # 1
    (-10.85098, 0.49, None),
    (49.53348, 6.0, 1.51633),
    (-26.49604, 16.82464, None),
    (INF, 18.37176, None),  # 5
    (222.0438, 6.0, 1.51633),
    (-47.17275, 0.2, None),
    (111.8037, 6.5, 1.51633),
    (-37.94266, 1.67, None),
    (-27.35538, 2.0, 1.620041),  # 10
    (3803.131, 80.96, None),
    (INF, 2.5, 1.49171),
    (-56.75, 114.718, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6454438B1/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            extra = {"conic": ASPHERES[first + i - 1][0]}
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
out["f1"] = focal_length(build(ROWS[0:4], first=1))
print(json.dumps(out))
