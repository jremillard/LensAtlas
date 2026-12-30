"""Lithography lens with six mirrors for extreme ultraviolet light, NA 0.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 1.0  # no value depends on it
DISTANCE = 806.775  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-91.388, 5.4676e-10, 7.0301e-15, -1.4409e-19, 2.1657e-25, 5.5712e-30),
    3: (-0.6493, 3.7924e-11, 3.2952e-18, -1.1462e-21, 8.4115e-26, -4.902e-30),
    5: (-0.23288, 3.3571e-10, 1.824e-14, -1.9218e-19, -4.2667e-23, 2.9468e-27),
    6: (-0.006418, 3.9345e-11, 1.8257e-16, -6.9023e-22, 1.3692e-26, -6.2042e-32),
    7: (1.5857, -1.7764e-09, 7.797e-14, -1.2619e-18, 5.4017e-22, -3.8012e-26),
    8: (0.089884, -4.2455e-12, 1.4898e-17, 1.4824e-22, -7.055e-28, 6.6775e-32),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1997.63, -328.184, "mirror"),  # 1
    (INF, -399.404, None),
    (1148.069, 649.7918, "mirror"),
    (INF, 132.9323, None),
    (486.7841, -277.569, "mirror"),  # 5
    (660.9159, 890.6587, "mirror"),
    (393.8628, -476.472, "mirror"),
    (580.3377, 501.472, "mirror"),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6985210B2/table-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
