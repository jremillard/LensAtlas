"""Mirror and lens projection system for 193 nm, reduction 5 times, F/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.193  # um
STOP = 10
EPD = 1.0  # no value depends on it
DISTANCE = 496.84  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -1.45e-08, 3.2e-13, 0.0, 0.0),
    10: (0.0, 2.4233e-07, 2.2897e-11, 1.6851e-15, -1.3901e-19),
    11: (0.0, 1.9573e-09, 1.1446e-12, 2.3025e-16, -6.002e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (232.659, 13.027, 1.560769),  # 1
    (-1307.074, 17.669, None),
    (-217.552, 7.682, 1.560769),
    (222.203, 48.397, None),
    (INF, 9.768, 1.560769),  # 5
    (-209.132, 0.163, None),
    (732.966, 5.024, 1.560769),
    (INF, 0.8, None),
    (INF, 5.028, 1.560769),
    (INF, 90.426, None),  # 10
    (-90.426, -24.556, "mirror"),
    (-65.869, 55.411, "mirror"),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4757354A/example-1")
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
