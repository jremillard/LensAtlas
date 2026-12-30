"""Lithography lens with two mirrors on one axis for 157 nm, 4 times smaller, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.157  # um
STOP = 15
EPD = 1.0  # no value depends on it
DISTANCE = 83.739  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 3.268074e-08, -6.656739e-12, 1.084352e-16, -1.466501e-20, 2.506755e-24, -9.840963e-29),
    4: (0.0, -5.945159e-08, 9.367805e-12, -3.675672e-16, 1.878106e-20, -1.827522e-24, 7.013708e-29),
    5: (0.0, -1.045454e-08, 9.094085e-13, 4.644093e-17, 6.202292e-19, -1.9634e-22, 2.716627e-26),
    7: (0.0, -1.020658e-08, -2.127267e-13, -2.970263e-17, 1.066496e-19, -2.877088e-23, 3.146892e-27),
    9: (0.0, -1.045454e-08, 9.094085e-13, 4.644093e-17, 6.202292e-19, -1.9634e-22, 2.716627e-26),
    12: (0.0, 1.276943e-08, -3.269379e-14, -1.148753e-18, 1.87103e-22, -9.175707e-27, 1.62937e-31),
    13: (0.0, -1.17728e-07, -9.735382e-12, -5.058594e-16, -7.79408e-20, 1.160369e-23, -1.219551e-27),
    16: (0.0, 7.415847e-08, -1.533594e-11, 2.908683e-15, -1.312466e-19, -2.557773e-22, 5.424698e-26),
    18: (-0.2765242, -4.548406e-09, 8.093119e-12, -1.772233e-15, -2.169524e-18, 3.623462e-22, -1.873086e-25),
    20: (-3.45239, -1.157411e-07, -3.193404e-11, -1.695026e-15, 3.936837e-18, 2.639407e-22, -5.908244e-25),
    22: (0.0, 1.441342e-07, 1.875541e-11, 8.365199e-15, -6.884476e-18, 7.408468e-21, -4.850248e-25),
    24: (-0.5937621, -2.497358e-07, -8.672718e-11, -1.119851e-14, -1.058646e-17, 1.061653e-20, -1.104395e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (989.392, 18.0, 1.56),  # 1
    (-3595.508, 1.697, None),
    (236.0, 24.359, 1.56),
    (2462.14, 300.511, None),
    (-114.548, 18.0, 1.56),  # 5
    (-946.909, 7.879, None),
    (-185.804, -7.879, "mirror"),
    (-946.909, -18.0, 1.56),
    (-114.548, -286.511, None),
    (1428.922, 324.39, "mirror"),  # 10
    (380.0, 48.405, 1.56),
    (-345.892, 434.726, None),
    (102.426, 18.0, 1.56),
    (225.926, 45.944, None),
    (INF, 21.343, None),  # 15
    (2291.779, 28.288, 1.56),
    (-232.971, 1.0, None),
    (68.389, 22.403, 1.56),
    (275.504, 1.0, None),
    (139.927, 19.297, 1.56),  # 20
    (275.224, 5.771, None),
    (-963.793, 27.452, 1.56),
    (-228.789, 1.0, None),
    (106.934, 18.0, 1.56),
    (-742.488, 11.186, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6995918B2/example-1")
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
out["magnification"] = abs(magnification(lens))
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
