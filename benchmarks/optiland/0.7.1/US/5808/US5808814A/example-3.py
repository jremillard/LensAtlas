"""Lithography lens for 248 nm, NA 0.6, example 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 27
EPD = 1.0  # no value depends on it
DISTANCE = 100.022  # of the object

ROWS = [  # radius, thickness, index
    (1035.4918, 23.355, 1.50839),  # 1
    (-243.8838, 0.882, None),
    (202.542, 26.395, 1.50839),
    (-583.4769, 18.415, None),
    (189.226, 13.827, 1.50839),  # 5
    (109.2412, 14.229, None),
    (260.5493, 13.2, 1.50839),
    (112.2878, 21.138, None),
    (-129.3924, 13.2, 1.50839),
    (162.7234, 70.326, None),  # 10
    (-93.7255, 35.314, 1.50839),
    (-130.6305, 0.5, None),
    (-434.5127, 24.568, 1.50839),
    (-189.6052, 0.5, None),
    (3472.0293, 29.708, 1.50839),  # 15
    (-332.9038, 0.5, None),
    (279.0422, 44.078, 1.50839),
    (-424.556, 0.5, None),
    (233.3057, 24.361, 1.50839),
    (693.7685, 0.5, None),  # 20
    (147.2276, 29.622, 1.50839),
    (102.9836, 35.341, None),
    (-223.2687, 13.2, 1.50839),
    (133.9612, 31.903, None),
    (-126.4786, 14.396, 1.50839),  # 25
    (-9000.0, 36.951, None),
    (INF, 14.768, None),
    (-490.9308, 24.929, 1.50839),
    (-190.8527, 0.5, None),
    (698.5103, 28.798, 1.50839),  # 30
    (-406.1288, 0.5, None),
    (261.7071, 38.226, 1.50839),
    (-823.4878, 18.27, None),
    (-233.8363, 13.2, 1.50839),
    (-408.9672, 0.5, None),  # 35
    (353.5677, 38.745, 1.50839),
    (-415.4598, 0.5, None),
    (138.1435, 37.331, 1.50839),
    (794.2109, 0.5, None),
    (121.6915, 23.093, 1.50839),  # 40
    (169.5366, 13.835, None),
    (-980.2205, 41.588, 1.50839),
    (49.9566, 12.423, None),
    (49.4098, 19.963, 1.50839),
    (763.1561, 15.401, None),  # 45
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5808814A/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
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
