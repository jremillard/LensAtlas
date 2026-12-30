"""Lithography lens with a concave mirror, 193 nm, NA 0.6, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1933  # um
STOP = 35
EPD = 1.0  # no value depends on it
DISTANCE = 61.9347  # of the object

ROWS = [  # radius, thickness, index
    (-179.5776, 20.0, 1.56033),  # 1
    (-282.5988, 0.5, None),
    (454.165, 22.901, 1.56033),
    (-252.3208, 5.836, None),
    (233.6302, 20.0, 1.56033),  # 5
    (1110.1931, 33.789, None),
    (-303.6817, 20.0, 1.56033),
    (181.8725, 19.204, None),
    (-270.4288, 20.0, 1.50146),
    (21100.7147, 17.698, None),  # 10
    (-148.2217, 20.0, 1.56033),
    (-849.3763, 24.229, None),
    (-286.5078, 20.0, 1.56033),
    (-206.8107, 0.5, None),
    (772.3575, 36.184, 1.56033),  # 15
    (-275.2952, 0.5, None),
    (-588.4319, 20.0, 1.56033),
    (-280.6383, 5.486, None),
    (-240.2882, 20.0, 1.56033),
    (-450.1379, 0.5, None),  # 20
    (-6350.6655, 20.0, 1.56033),
    (-631.0481, 100.0, None),
    (INF, -270.0, "mirror"),
    (INF, -110.0, 1.56033),
    (INF, 110.0, "mirror"),  # 25
    (INF, 37.334, None),
    (-202.0637, 20.0, 1.56033),
    (-353.9158, 0.5, None),
    (-571.0735, -0.5, "mirror"),
    (-353.9158, -20.0, 1.56033),  # 30
    (-202.0637, -37.334, None),
    (INF, -110.0, 1.56033),
    (INF, -110.0, 1.56033),
    (INF, -10.0, None),
    (INF, -5.0, None),  # 35
    (-192.8373, -31.424, 1.56033),
    (-665.8447, -12.739, None),
    (1564.0875, -35.0, 1.56033),
    (-250.0795, -19.121, None),
    (-407.4761, -35.0, 1.50146),  # 40
    (617.7314, -0.5, None),
    (-231.8625, -35.0, 1.50146),
    (13701.5774, -5.993, None),
    (-127.4513, -26.172, 1.50146),
    (-2284.2542, -5.838, None),  # 45
    (571.761, -23.983, 1.56033),
    (-342.8918, -0.5, None),
    (-213.0073, -45.0, 1.56033),
    (1139.9867, -3.123, None),
    (-429.231, -20.0, 1.56033),  # 50
    (-3000.0, -17.0, None),  # 51
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6208473B1/table-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
