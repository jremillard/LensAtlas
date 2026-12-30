"""Catadioptric lithography lens for 366 nm, 4 times smaller, NA 0.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.3655  # um
STOP = 25
EPD = 1.0  # no value depends on it
DISTANCE = 59.296  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    25: (0.0, -1.27285e-09, -1.92865e-14, 6.21813e-19, -6.80975e-23, 6.04233e-27, 3.64479e-32),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-620.7809, 20.2974, 1.66611),  # 1
    (361.8305, 2.6174, None),
    (515.7935, 39.8858, 1.66611),
    (-455.1015, 14.7197, None),
    (431.3189, 36.9329, 1.53565),  # 5
    (-239.4002, 0.5, None),
    (-259.6013, 26.3534, 1.66611),
    (685.3286, 1.4303, None),
    (361.5709, 23.3934, 1.58001),
    (-1853.2955, 131.8538, None),  # 10
    (INF, -77.8469, "mirror"),
    (-429.295, -32.3086, 1.55946),
    (455.4247, -27.6206, None),
    (401.0363, -12.0, 1.53565),
    (-180.0031, -5.6227, None),  # 15
    (-258.4722, -26.1321, 1.63583),
    (1301.3764, -2.0, None),
    (-1282.8931, -12.0, 1.53565),
    (-180.2226, -19.7282, None),
    (INF, -91.7349, 1.47447),  # 20
    (INF, 91.7349, "mirror"),
    (INF, 2.0, None),
    (INF, 6.0, 1.47447),
    (INF, 18.2715, None),
    (-342.8790871187, -18.2715, "mirror"),  # 25
    (INF, -6.0, 1.47447),
    (INF, -2.0, None),
    (INF, -91.7349, 1.47447),
    (INF, -70.0, 1.47447),
    (INF, -2.0, None),  # 30
    (INF, -4.5, 1.47447),
    (INF, -0.5, None),
    (-119.8912, -18.6508, 1.62732),
    (-610.684, -0.5, None),
    (-114.1327, -21.1139, 1.53565),  # 35
    (384.9135, -13.0576, 1.602),
    (-70.2077, -2.8552, None),
    (-85.7858, -16.9147, 1.62732),
    (-400.324, -0.818, None),
    (-151.5235, -19.581, 1.62732),  # 40
    (-54.0114, -6.3947, 1.55946),
    (-2011.1057, -4.0, None),  # 42
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5537260A/table-3")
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
