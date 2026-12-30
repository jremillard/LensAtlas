"""Lithography system of four mirrors, 13 nm, NA 0.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 460.7807  # of the object

ASPHERES = {  # surface: K, A6
    1: (-1.752716, -1.55889e-14),
    2: (-0.09439, 0.0),
    4: (1.06951, -4.36798e-13),
    5: (0.180827, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (392.0200400644, -276.9094, "mirror"),  # 1
    (448.2134213027, 289.2205, "mirror"),
    (INF, -0.1432, None),
    (250.8182946864, -129.3603, "mirror"),
    (234.5672351795, 156.4125, "mirror"),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5063586A/table-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
