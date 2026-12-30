"""Viewfinder with an eyepiece that tilts, relay lens, 0.5 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.00029678, -2.0454e-05, 1.7041e-06),
    5: (0.0, 1.3818e-06, -1.2111e-06, 2.2331e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (24.6259, 2.0, 1.49241),  # 1
    (-8.9357, 9.4936, None),
    (11.704, 4.3064, 1.49241),
    (-43.642, 46.0018, None),
    (-79.1357, 3.0129, 1.49241),  # 5
    (-59.7476, 1.0152, None),
    (38.8013, 4.1963, 1.7859),
    (-10.8582, 1.3597, 1.84666),
    (-35.6486, 63.6451, None),
    (-39.8188, 2.9995, 1.49241),  # 10
    (-14.4644, 10.7364, None),
    (16.436, 4.3186, 1.49241),
    (101.641, 19.4237, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5557458A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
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
out["front"] = focal_length(build(ROWS[4:9], first=5))
print(json.dumps(out))
