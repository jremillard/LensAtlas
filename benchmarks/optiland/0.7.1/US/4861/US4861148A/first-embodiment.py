"""Lithography lens with four mirrors and two plates, 1/5, NA 0.38, 200 nm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.2  # um
STOP = 4
EPD = 1.0  # no value depends on it
DISTANCE = 271.1  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -1.67e-11, -4.08e-16, -3.42e-21, 3.73e-27),
    3: (0.0, -2.31e-09, -8.16e-15, -2.51e-20, 8.64e-26),
    6: (0.0, 2.88e-07, 2.54e-11, 1.96e-15, -1.69e-19),
    7: (0.0, 2.08e-09, 1.27e-12, 2.68e-16, -7.28e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (322.342, -120.17, "mirror"),  # 1
    (442.512, 442.512, "mirror"),
    (INF, 5.935, 1.560769),
    (INF, 0.119, None),
    (INF, 5.935, 1.560769),  # 5
    (INF, 88.502, None),
    (-88.502, -24.034, "mirror"),
    (-64.468, 54.2315, "mirror"),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4861148A/first-embodiment")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
