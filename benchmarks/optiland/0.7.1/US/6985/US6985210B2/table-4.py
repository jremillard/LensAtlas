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
DISTANCE = 786.7828  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (36.028, 2.7656e-09, 1.3237e-14, 5.6475e-20, 1.4711e-23),
    3: (-3.0142, 3.2384e-10, -6.8499e-16, -1.8748e-20, 1.0985e-24),
    5: (1.9328, -1.6611e-08, -4.9082e-13, 2.9169e-17, -3.8673e-27),
    6: (-0.12442, -1.0927e-11, 2.7712e-16, -2.0608e-21, 3.6395e-26),
    7: (8.5377, -6.9001e-09, -2.2929e-13, -8.9645e-18, -2.1791e-27),
    8: (0.14526, 3.2069e-11, 3.3003e-16, 5.1329e-21, -1.7296e-25),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1522.9647, -275.3849, "mirror"),  # 1
    (INF, -461.3979, None),
    (922.8035, 452.3057, "mirror"),
    (INF, 95.0, None),
    (273.0204, -218.5016, "mirror"),  # 5
    (511.132, 834.1959, "mirror"),
    (434.1472, -326.2172, "mirror"),
    (440.9571, 363.2172, "mirror"),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6985210B2/table-4")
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
