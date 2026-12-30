"""Lithography lens with a beam splitter and a concave mirror for 193 nm, NA 0.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1933  # um
STOP = 29
EPD = 1.0  # no value depends on it
DISTANCE = 57.331  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -3.21495e-08, 9.73748e-13, -4.86853e-17, 1.34711e-21),
    27: (0.0, 1.39028e-08, 1.39351e-13, 2.09333e-18, 1.65121e-22),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-153.1541, 23.661, 1.56033),  # 1
    (-230.8002, 0.5, None),
    (235.6958, 15.0, 1.56033),
    (210.0, 96.454, None),
    (-124.5527, 15.014, 1.56033),  # 5
    (-223.1037, 2.735, None),
    (-1189.4584, 29.677, 1.56033),
    (-231.4485, 3.773, None),
    (1693.4491, 25.538, 1.56033),
    (-482.0075, 6.363, None),  # 10
    (449.2508, 24.083, 1.56033),
    (-5305.8747, 70.0, None),
    (INF, 65.0, 1.56033),
    (INF, -65.0, "mirror"),
    (INF, -6.748, None),  # 15
    (710.0054, -15.0, 1.56033),
    (-371.7333, -20.039, None),
    (516.7041, 20.039, "mirror"),
    (-371.7333, 15.0, 1.56033),
    (710.0054, 6.748, None),  # 20
    (INF, 65.0, 1.56033),
    (INF, 65.0, 1.56033),
    (INF, 0.5, None),
    (332.3467, 15.306, 1.56033),
    (168.1156, 130.0, None),  # 25
    (INF, -100.0, "mirror"),
    (-443.0711, -23.168, 1.56033),
    (733.1198, -10.0, None),
    (INF, -10.0, None),
    (-286.7891, -25.014, 1.50146),  # 30
    (7561.5538, -10.137, None),
    (492.8999, -25.0, 1.56033),
    (1269.2772, -58.855, None),
    (-1033.9777, -25.0, 1.56033),
    (432.9074, -0.5, None),  # 35
    (-229.562, -26.638, 1.56033),
    (2047.5408, -0.5, None),
    (-127.6925, -24.732, 1.50146),
    (-419.1295, -9.601, None),
    (833.6161, -36.247, 1.56033),  # 40
    (973.7202, -0.5, None),
    (-1242.0973, -56.0, 1.56033),
    (23719.9498, -12.0, None),  # 43
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6081382A/example-1")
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
