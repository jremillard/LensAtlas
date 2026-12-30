"""Lithography lens with a beam splitter and a concave mirror for 193 nm, NA 0.8. Optiland 0.7.1.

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
DISTANCE = 45.779  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (1.14032, 6.40687e-09, 1.32104e-14, 3.53193e-19, -5.56927e-24),
    21: (1.14032, 6.40687e-09, 1.32104e-14, 3.53193e-19, -5.56927e-24),
    33: (-2.69288, 3.84944e-09, 1.08895e-14, 1.14774e-21, -3.05554e-24),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-334.1305, 48.066, 1.56033),  # 1
    (725.6366, 50.024, None),
    (418.387, 38.81, 1.56033),
    (1086.6168, 44.046, None),
    (-150.8403, 27.176, 1.56033),  # 5
    (-230.4165, 1.505, None),
    (-928.0353, 29.029, 1.56033),
    (-315.2488, 1.088, None),
    (-7635.0848, 30.35, 1.56033),
    (-464.3986, 0.5, None),  # 10
    (1401.6433, 32.18, 1.56033),
    (-643.1938, 70.652, None),
    (INF, 85.0, 1.56033),
    (INF, -85.0, "mirror"),
    (INF, -1.0, None),  # 15
    (INF, -8.0, 1.56033),
    (INF, -0.5, None),
    (-4072.6632, -20.0, 1.56033),
    (-346.9845, -29.749, None),
    (694.6245, 29.749, "mirror"),  # 20
    (-346.9845, 20.0, 1.56033),
    (-4072.6632, 0.5, None),
    (INF, 8.0, 1.56033),
    (INF, 1.0, None),
    (INF, 85.0, 1.56033),  # 25
    (INF, 85.0, 1.56033),
    (INF, 1.0, None),
    (INF, 8.0, 1.56033),
    (INF, 0.5, None),
    (1777.8289, 20.015, 1.56033),  # 30
    (227.6422, 180.0, None),
    (INF, -140.0, "mirror"),
    (-512.9805, -36.668, 1.56033),
    (1543.4659, -5.0, None),
    (INF, -8.025, None),  # 35
    (-438.3116, -44.882, 1.56033),
    (-8385.5474, -12.948, None),
    (-336.3081, -35.261, 1.56033),
    (-1238.6529, -54.431, None),
    (315.8425, -28.0, 1.56033),  # 40
    (430.0, -0.5, None),
    (INF, -25.77, 1.56033),
    (585.7079, -0.5, None),
    (-942.8948, -30.0, 1.56033),
    (2032.4766, -0.5, None),  # 45
    (-201.22, -25.729, 1.56033),
    (-367.18, -1.0, None),
    (-127.6266, -30.529, 1.56033),
    (-253.4279, -14.686, None),
    (-696.3401, -15.0, 1.56033),  # 50
    (-86.3431, -3.483, None),
    (-92.4548, -53.0, 1.56033),
    (-4239.8801, -11.6, None),  # 53
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6081382A/example-2")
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
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
