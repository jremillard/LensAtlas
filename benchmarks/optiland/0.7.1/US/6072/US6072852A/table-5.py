"""Five-mirror projection system for extreme ultraviolet light, NA 0.18, 1/4x. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it
DISTANCE = 351.14151  # of the object

ASPHERES = {  # surface: K, A6, A8
    1: (1.626111, 3.4982e-16, -7.10116e-22),
    2: (0.339465, 5.75903e-15, 9.51256e-20),
    3: (0.026174, 1.14397e-17, 7.74632e-23),
    4: (2.592761, -9.00925e-15, -2.72277e-19),
    5: (0.346595, -9.70172e-16, -1.56756e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1277.3186526843, -292.381122, "mirror"),  # 1
    (-417.6341858639, 504.794891, "mirror"),
    (-757.3290518998, -496.445439, "mirror"),
    (-448.0969323284, 193.582965, "mirror"),
    (-392.0261873493, -260.692804, "mirror"),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6072852A/table-5")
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
    index = -index  # an odd number of mirrors: the light runs backward
    return -value(y[1]) / (value(u[-2]) * index)


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
