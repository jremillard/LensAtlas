"""Lithography lens of quartz glass for 248 nm, NA 0.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.2484  # um
STOP = 31
EPD = 1.0  # no value depends on it
DISTANCE = 64.281  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -8.99872e-08, 1.88253e-12, -6.92844e-17, 6.86429e-21, -1.21174e-24, 7.08409e-29),
    14: (0.0, 1.00733e-08, -9.57452e-14, 2.76746e-19, -2.57352e-23, 7.72339e-28, -4.21223e-32),
    24: (0.0, 4.32781e-08, -7.29382e-13, -1.89306e-17, 1.26587e-21, -1.84258e-26, 0.0),
    41: (0.0, -1.11168e-08, 1.6991e-13, -1.71278e-18, -2.32359e-22, 5.3617e-28, 7.75398e-32),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 25.5, 1.50839),  # 1
    (211.275, 41.253, None),
    (-112.355, 15.0, 1.50839),
    (1957.054, 8.327, None),
    (-1339.441, 37.9, 1.50839),  # 5
    (-226.291, 1.0, None),
    (-2414.978, 46.229, 1.50839),
    (-235.64, 1.0, None),
    (1026.407, 48.054, 1.50839),
    (-395.138, 1.0, None),  # 10
    (353.73, 49.482, 1.50839),
    (-1276.637, 1.0, None),
    (209.039, 50.371, 1.50839),
    (875.0, 1.0, None),
    (215.723, 44.255, 1.50839),  # 15
    (125.93, 32.223, None),
    (INF, 17.0, 1.50839),
    (170.295, 21.427, None),
    (-644.129, 15.0, 1.50839),
    (267.78, 83.89, None),  # 20
    (-111.25, 15.0, 1.50839),
    (766.547, 11.872, None),
    (-503.294, 53.098, 1.50839),
    (1355.0, 18.035, None),
    (-1349.778, 36.393, 1.50839),  # 25
    (-233.841, 1.0, None),
    (INF, 43.709, 1.50839),
    (-279.044, 1.0, None),
    (298.15, 55.792, 1.50839),
    (-1235.697, 12.3, None),  # 30
    (INF, 16.855, None),
    (-795.958, 24.0, 1.50839),
    (278.236, 27.029, None),
    (500.126, 58.684, 1.50839),
    (-393.024, 10.492, None),  # 35
    (2955.5, 32.879, 1.50839),
    (-626.544, 1.0, None),
    (201.11, 49.96, 1.50839),
    (730.074, 1.0, None),
    (162.066, 45.261, 1.50839),  # 40
    (280.0, 5.759, None),
    (159.106, 53.928, 1.50839),
    (492.581, 6.294, None),
    (INF, 53.0, 1.50839),
    (INF, 10.468, None),  # 45
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6912094B2/embodiment-1")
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
