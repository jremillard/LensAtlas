"""Catadioptric lithography lens for 248 nm, 4 times smaller, NA 0.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 414.498  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 3.95493e-13, 1.68923e-17, 3.38178e-23, 1.34005e-27),
    20: (0.0, -3.4099e-11, -1.16056e-16, -2.45212e-22, -2.60273e-27),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8211.322, 38.636, 1.508385),  # 1
    (-439.506, 0.1, None),
    (239.531, 74.172, 1.508385),
    (1059.356, 0.1, None),
    (220.874, 71.349, 1.508385),  # 5
    (192.087, 28.244, None),
    (9114.936, 13.285, 1.508385),
    (135.907, 347.569, None),
    (-236.652, 19.683, 1.508385),
    (-287.731, 551.277, None),  # 10
    (-1024.933, -551.277, "mirror"),
    (-287.731, -19.683, 1.508385),
    (-236.652, -314.837, None),
    (-149.845, -31.308, 1.508385),
    (-137.269, -33.137, None),  # 15
    (257.207, -10.0, 1.508385),
    (-315.674, -37.792, None),
    (-459.634, -27.954, 1.508385),
    (431.125, -848.56, None),
    (1044.12, 752.496, "mirror"),  # 20
    (106.792, 12.0, 1.508385),
    (105.55, 24.044, None),
    (344.933, 16.641, 1.508385),
    (-1397.225, 0.1, None),
    (105.435, 30.284, 1.508385),  # 25
    (890.603, 8.066, None),
    (-297.345, 32.551, 1.508385),
    (-486.516, 1.643, None),
    (154.666, 44.945, 1.508385),
    (-706.316, 24.77, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5668673A/embodiment-10")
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
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
