"""Projector lens for steep projection with three aspheric plastic or glass lenses, 15.7 mm, F/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.78  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.967, -4.7621e-08, -1.1887e-13, -1.9196e-15, -1.6656e-19),
    4: (-3.427, -2.1521e-08, -4.356e-12, 2.4159e-15, -8.8558e-19),
    5: (-0.961, -3.921e-07, 6.203e-12, -2.0548e-15, -6.7797e-18),
    6: (38.098, -4.6976e-09, -1.2979e-12, -2.7614e-15, 3.356e-19),
    7: (-4.661, -1.9806e-07, 1.0092e-11, -5.3323e-16, 8.8135e-21),
    8: (-137.657, -3.2553e-08, 3.676e-13, -2.1936e-18, 5.1099e-24),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 32.44, 1.51872),  # 1
    (INF, 104.17, None),
    (114.85, 20.0, 1.59142),
    (-112.32, 237.0, None),
    (-97.19, 10.0, 1.51872),  # 5
    (-543.21, 300.0, None),
    (-170.55, 15.0, 1.51872),
    (127.52, 700.0, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6771427B1/embodiment-2")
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
out["f_first"] = focal_length(build(ROWS[0:6], first=1))
out["f"] = None  # this program cannot calculate it
out["angle_first_10"] = None  # this program cannot calculate it
out["angle_last_10"] = None  # this program cannot calculate it
out["angle_first_20"] = None  # this program cannot calculate it
out["angle_last_20"] = None  # this program cannot calculate it
out["angle_first_29p81"] = None  # this program cannot calculate it
out["angle_last_29p81"] = None  # this program cannot calculate it
print(json.dumps(out))
