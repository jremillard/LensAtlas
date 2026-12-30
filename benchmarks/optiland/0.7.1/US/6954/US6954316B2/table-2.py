"""Lithography lens for 193 nm, NA 0.75, one aspheric surface. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.193304  # um
STOP = 44
EPD = 1.0  # no value depends on it
DISTANCE = 31.9993  # of the object
OBJECT_INDEX = 0.999982

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    21: (10.137327, 4.0139591e-08, 1.1813452e-13, 4.5259406e-17, -2.9594696e-21, 1.1174027e-24, -6.2923814e-29),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 14.5311, 0.999982),  # 1
    (-168.0171, 7.0, 1.560289),
    (494.67225, 7.8655, 0.999712),
    (2470.60478, 17.5906, 1.560289),
    (-238.16599, 0.7, 0.999712),  # 5
    (1299.55339, 17.5821, 1.560289),
    (-301.66419, 0.7, 0.999712),
    (481.31484, 18.6248, 1.560289),
    (-473.57399, 0.7, 0.999712),
    (266.88043, 21.7634, 1.560289),  # 10
    (-708.35185, 0.7, 0.999712),
    (214.11073, 26.1927, 1.560289),
    (100.96743, 23.5803, 0.999712),
    (-1862.02312, 6.3, 1.560289),
    (134.04061, 23.1274, 0.999712),  # 15
    (-258.8671, 6.3, 1.560289),
    (209.11797, 4.1357, 0.999712),
    (260.76414, 10.0, 1.560289),
    (306.31791, 26.7167, 0.999712),
    (-150.53952, 8.0, 1.560289),  # 20
    (-343.08973, 12.2234, 0.999712),
    (-255.62602, 14.5522, 1.501436),
    (-155.60089, 0.7135, 0.999712),
    (2570.44473, 36.4559, 1.560289),
    (-197.3411, 0.7, 0.999712),  # 25
    (658.21211, 37.533, 1.560289),
    (-304.78835, 12.5228, 0.999712),
    (165.31624, 40.9031, 1.560289),
    (-4380.57486, 4.7796, 0.999712),
    (229.18415, 15.0, 1.560289),  # 30
    (127.94022, 29.9427, 0.999712),
    (-406.54392, 6.3, 1.560289),
    (319.24233, 21.1149, 0.999712),
    (-194.65176, 6.3, 1.560289),
    (181.88877, 36.3561, 0.999712),  # 35
    (-117.18877, 6.3, 1.560289),
    (1557.90278, 19.4997, 0.999712),
    (-219.93598, 13.5189, 1.560289),
    (-188.67644, 0.7, 0.999712),
    (-1338.43234, 33.3397, 1.560289),  # 40
    (-203.66807, 0.7, 0.999712),
    (940.74664, 37.9766, 1.560289),
    (-328.34415, 7.0063, 0.999712),
    (INF, 0.0, 0.999712),
    (852.93737, 33.9995, 1.560289),  # 45
    (-429.06783, 0.7, 0.999712),
    (293.26753, 39.6485, 1.560289),
    (-1122.40839, 25.1587, 0.999712),
    (-250.45086, 12.0, 1.560289),
    (-2403.16353, 15.7564, 0.999712),  # 50
    (-418.77311, 35.6541, 1.560289),
    (-229.5138, 0.7, 0.999712),
    (157.59158, 29.5131, 1.560289),
    (411.55925, 0.7, 0.999712),
    (135.23398, 26.6934, 1.560289),  # 55
    (312.28548, 12.0796, 0.999712),
    (1974.55831, 12.0, 1.560289),
    (304.24095, 0.7, 0.999712),
    (135.28036, 33.4905, 1.560289),
    (56.37313, 1.2983, 0.999712),  # 60
    (53.46309, 33.2706, 1.501436),
    (351.0741, 3.0893, 0.999712),
    (INF, 3.0, 1.560289),
    (INF, 12.0, 0.999982),  # 64
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6954316B2/table-2")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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


out = {}
lens = build(ROWS, distance=DISTANCE, front=OBJECT_INDEX)
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
