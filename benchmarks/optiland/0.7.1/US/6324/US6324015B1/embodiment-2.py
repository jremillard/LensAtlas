"""Infrared f-theta lens for drilling circuit boards, 100 mm, f/4, 10.6 µm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (4.779, -1.787e-07, -3.659e-11, 4.576e-15, -1.651e-18),
    4: (3.174, 2.284e-07, -1.121e-11, -1.191e-14, 2.557e-19),
    6: (-2.056, 2.004e-08, 7.04e-13, -3.55e-17, 4.456e-20),
    7: (0.0, 2.967e-08, -1.581e-13, -5.356e-16, 1.611e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (107.305, 6.8, 2.403),  # 1
    (142.057, 11.6, None),
    (-104.489, 11.6, 2.403),
    (-199.37, 29.8, None),
    (-6388.903, 15.2, 4.003),  # 5
    (-193.332, 1.0, None),
    (2363.909, 11.8, 2.403),
    (320.612, 95.111, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6324015B1/embodiment-2")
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
