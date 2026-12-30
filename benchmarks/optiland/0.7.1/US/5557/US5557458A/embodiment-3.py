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
    1: (0.0, -0.00021177, -9.1324e-06, 1.1571e-06),
    8: (0.0, -1.5051e-05, 6.6766e-07, -2.0397e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (24.7852, 2.0, 1.49241),  # 1
    (-8.7808, 9.5644, None),
    (7.9924, 4.3255, 1.49241),
    (31.4555, 52.0044, None),
    (38.8011, 4.118, 1.7859),  # 5
    (-10.8596, 1.7011, 1.84666),
    (-35.6745, 0.9906, None),
    (INF, 38.9986, 1.49241),
    (INF, 39.4997, None),
    (-50.1465, 2.9904, 1.49241),  # 10
    (-13.6757, 10.7207, None),
    (17.0007, 4.4546, 1.49241),
    (86.0564, 19.3593, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5557458A/embodiment-3")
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
