"""Lens with mirror for 157 nm wafer scanners, NA 0.65, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.156  # um
STOP = 39
EPD = 1.0  # no value depends on it
DISTANCE = 20.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -2.31151e-09, -1.07657e-13, 6.79561e-18, 2.00076e-22),
    7: (0.0, 2.08708e-09, 1.0152e-13, -9.36224e-18, -1.0908e-22),
    9: (0.0, -5.96956e-09, -8.04409e-14, 5.94035e-18, -5.11225e-23),
    10: (0.0, -2.70202e-09, -1.6565e-13, -3.19705e-18, -7.22147e-22),
    12: (0.0, -8.96367e-09, -1.12007e-13, -3.76263e-19, 2.05581e-23),
    16: (0.0, -8.96367e-09, -1.12007e-13, -3.76263e-19, 2.05581e-23),
    18: (0.0, -2.70202e-09, -1.6565e-13, -3.19705e-18, -7.22147e-22),
    19: (0.0, -5.96956e-09, -8.04409e-14, 5.94035e-18, -5.11225e-23),
    21: (0.0, 2.08708e-09, 1.0152e-13, -9.36224e-18, -1.0908e-22),
    23: (0.0, -2.31151e-09, -1.07657e-13, 6.79561e-18, 2.00076e-22),
    26: (0.0, -1.61303e-09, -1.32885e-14, 1.1223e-17, -2.79049e-22),
    28: (0.0, 1.78392e-09, 4.84443e-14, -3.85332e-17, 1.35532e-21),
    30: (0.0, 2.52762e-08, 5.92624e-13, 1.46825e-17, -1.27357e-21),
    32: (0.0, -4.27239e-09, -2.52857e-13, 6.11208e-17, 1.98023e-22),
    33: (0.0, -7.13446e-09, -3.58473e-13, 9.76519e-18, -1.44877e-22),
    36: (0.0, 8.1361e-09, -5.19537e-13, 1.03493e-17, 4.52136e-23),
    38: (0.0, 2.02344e-08, 4.8699e-13, -7.09243e-18, 1.98192e-22),
    41: (0.0, 3.79939e-08, 2.4817e-11, 2.78364e-15, 2.21665e-19),
    43: (0.0, -1.42506e-08, -1.28262e-12, 5.98993e-16, 7.79998e-20),
    44: (0.0, -9.2148e-08, 1.75784e-11, 5.73035e-15, 7.03403e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 10.0, 1.56),  # 1
    (INF, 95.0, None),
    (INF, -149.71733, "mirror"),
    (-682.92265, -30.0, 1.56),
    (-588.26859, -1.333333, None),  # 5
    (-430.94316, -40.0, 1.56),
    (1484.17685, -150.777176, None),
    (-267.06519, -30.0, 1.56),
    (-264.72399, -271.80338, None),
    (280.88127, -40.0, 1.56),  # 10
    (430.96701, -47.25952, None),
    (173.49424, -24.634368, 1.56),
    (875.59639, -23.962719, None),
    (283.82726, 23.962719, "mirror"),
    (875.59639, 24.634368, 1.56),  # 15
    (173.49424, 47.25952, None),
    (430.96701, 40.0, 1.56),
    (280.88127, 271.80338, None),
    (-264.72399, 30.0, 1.56),
    (-267.06519, 150.777176, None),  # 20
    (1484.17685, 40.0, 1.56),
    (-430.94316, 1.333333, None),
    (-588.26859, 30.0, 1.56),
    (-682.92265, 369.71733, None),
    (238.57662, 60.0, 1.56),  # 25
    (-1018.49483, 0.1, None),
    (537.43794, 60.0, 1.56),
    (-1553.84088, 5.862119, None),
    (-871.09012, 33.333333, 1.56),
    (889.60239, 20.20585, None),  # 30
    (-485.37887, 35.2, 1.56),
    (370.2558, 345.89097, None),
    (-374.83682, 35.2, 1.56),
    (-212.27674, 0.1, None),
    (252.25212, 34.2144, 1.56),  # 35
    (1101.27714, 41.001563, None),
    (158.00018, 43.110144, 1.56),
    (426.66235, 11.751647, None),
    (INF, 71.207488, None),
    (261.87894, 49.757164, 1.56),  # 40
    (129.89231, 5.696443, None),
    (111.81396, 20.0, 1.56),
    (-713.41458, 0.684288, None),
    (139.86748, 53.916336, 1.56),
    (-390.6954, 5.0, None),  # 45
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6707616B1/embodiment-2")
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
out["image"] = focus(lens)
print(json.dumps(out))
