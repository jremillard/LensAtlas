"""Catadioptric lithography lens for 193 nm, 4 times smaller, NA 0.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1933  # um
STOP = 25
EPD = 1.0  # no value depends on it
DISTANCE = 60.4852  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    25: (0.0, -1.92013e-09, -3.5084e-14, 2.95934e-19, -1.10495e-22, 9.03439e-27, -1.39494e-31),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-205.5158, 15.2158, 1.56029),  # 1
    (539.1791, 8.8054, None),
    (2080.97, 32.4984, 1.56029),
    (-210.6539, 1.2676, None),
    (310.4463, 40.7304, 1.50124),  # 5
    (700.3748, 0.5, None),
    (634.182, 27.5892, 1.56029),
    (-798.8523, 0.5, None),
    (1480.0597, 25.4322, 1.56029),
    (1312.1247, 136.2343, None),  # 10
    (INF, -74.0, "mirror"),
    (-761.9176, -19.215, 1.56029),
    (1088.9351, -19.9465, None),
    (648.8361, -12.0, 1.50124),
    (-202.5872, -7.6304, None),  # 15
    (-400.4276, -25.8769, 1.56029),
    (458.506, -2.0, None),
    (-818.0922, -27.5927, 1.50124),
    (-168.5034, -20.5014, None),
    (INF, -91.7553, 1.56029),  # 20
    (INF, 91.7553, "mirror"),
    (INF, 2.0, None),
    (INF, 6.0, 1.56029),
    (INF, 18.1636, None),
    (-348.7431297603, -18.1636, "mirror"),  # 25
    (INF, -6.0, 1.56029),
    (INF, -2.0, None),
    (INF, -91.7553, 1.56029),
    (INF, -70.0, 1.56029),
    (INF, -2.0, None),  # 30
    (INF, -4.5, 1.56029),
    (INF, -0.5, None),
    (-112.0665, -21.4866, 1.56029),
    (-597.6805, -0.5, None),
    (-116.3137, -24.094, 1.50124),  # 35
    (282.314, -13.7306, 1.56029),
    (-66.5293, -2.6346, None),
    (-77.2627, -17.9594, 1.56029),
    (-374.48, -0.5452, None),
    (-130.1381, -20.8147, 1.56029),  # 40
    (-57.1295, -6.1425, 1.50124),
    (-7305.8777, -4.0, None),  # 42
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5537260A/table-2")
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
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
out["bf"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
