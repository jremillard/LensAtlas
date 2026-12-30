"""Lithography lens with mirrors, 157 nm, NA 0.75, table 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1576  # um
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 185.8256  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.7764e-08, -3.15876e-13, -4.58542e-18, -4.33089e-22, 0.0, 0.0),
    3: (0.0, -2.26166e-07, 6.74494e-13, 2.78902e-16, -8.28386e-21, -1.96187e-26, 0.0),
    6: (0.0, -1.79523e-07, 3.3689e-11, 2.84625e-15, -3.81299e-19, 4.9439e-23, 0.0),
    7: (0.0, 1.11972e-07, -5.67876e-12, 4.12815e-16, 5.65399e-20, -2.14735e-23, 0.0),
    10: (0.0, -5.63527e-08, 3.24172e-13, -5.77177e-17, 5.45422e-21, 0.0, 0.0),
    13: (0.0, 1.28904e-07, 2.37711e-12, 3.46806e-16, -1.34551e-22, 2.4404e-24, 0.0),
    15: (0.0, -5.43671e-08, 4.63484e-12, 1.53536e-14, -1.26491e-17, 0.0, 0.0),
    18: (0.0, -9.80093e-09, 1.49653e-14, 9.52668e-18, -5.35859e-22, 1.5278e-26, -1.91921e-31),
    20: (0.0, -9.80093e-09, 1.49653e-14, 9.52668e-18, -5.35859e-22, 1.5278e-26, -1.91921e-31),
    24: (0.0, -9.80093e-09, 1.49653e-14, 9.52668e-18, -5.35859e-22, 1.5278e-26, -1.91921e-31),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (169.7986, 25.12, 1.56),  # 1
    (828.2434, 248.638, None),
    (419.3057, 17.377, 1.56),
    (-358.6668, 1.0, None),
    (99.9661, 38.596, 1.56),  # 5
    (141.0006, 11.462, None),
    (64162.6646, 15.0, 1.56),
    (156.1861, 10.033, None),
    (INF, 115.356, None),
    (126.7181, 39.667, 1.56),  # 10
    (140.6882, 48.857, None),
    (360.0217, 32.301, 1.56),
    (-111.163, 60.049, None),
    (168.2754, 60.0, 1.56),
    (188.7785, 14.271, None),  # 15
    (INF, 253.659, None),
    (1763.6223, 39.73, 1.56),
    (604.2607, 12.936, None),
    (INF, -12.936, "mirror"),
    (604.2607, -39.73, 1.56),  # 20
    (1763.6223, -213.659, None),
    (341.671, 213.659, "mirror"),
    (1763.6226, 39.73, 1.56),
    (604.2607, 25.936, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6473243B1/embodiment-5")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
