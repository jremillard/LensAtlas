"""Compact projection television lens of three lenses, 103.305 mm F/1.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.226401, -8.90561e-08, 8.30701e-11, -1.38306e-14, 2.635e-18),
    2: (0.0, 4.33459e-07, 1.55682e-10, -1.15839e-14, 4.64431e-18),
    5: (-0.396257, -2.10108e-06, 3.82498e-09, -1.90113e-12, 4.60694e-16),
    6: (-8.61001, -1.71377e-06, 1.56053e-09, -5.26639e-13, 5.87925e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (60.631, 22.5, 1.49294),  # 1
    (262.07, 43.71, None),
    (182.454, 11.3, 1.66152),
    (-158.3, 40.32, None),
    (-35.731, 3.5, 1.49294),  # 5
    (-231.986, 12.5, None),
    (INF, 11.3, 1.50701),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4690515A/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
