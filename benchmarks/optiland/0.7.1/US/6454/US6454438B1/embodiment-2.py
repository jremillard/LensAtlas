"""Illumination lens of a liquid crystal projector, relay with Fresnel lens, 5 elements. Optiland 0.7.1.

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
    11: (-0.522915,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-57.06531, 7.3, 1.51633),  # 1
    (-12.49949, 0.2, None),
    (38.63656, 5.85, 1.51633),
    (-29.74778, 16.48378, None),
    (INF, 8.5505, None),  # 5
    (119.3849, 8.25, 1.51633),
    (-20.879, 1.24, None),
    (-17.13828, 2.0, 1.620041),
    (-34.36399, 95.99, None),
    (INF, 2.5, 1.49171),  # 10
    (-56.75, 114.718, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6454438B1/embodiment-2")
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
