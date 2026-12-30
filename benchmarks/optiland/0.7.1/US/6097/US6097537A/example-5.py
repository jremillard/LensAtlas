"""Lithography lens with a concave mirror and an off-axis slit for 193 nm, NA 0.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.193  # um
STOP = 47
EPD = 1.0  # no value depends on it
DISTANCE = 85.1  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    37: (0.0, -8.88458e-09, 5.5725e-15, -3.1404e-19, -4.62916e-23),
    49: (0.0, 1.68833e-08, 1.72714e-13, 2.25018e-18, 3.68469e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 105.0, 1.56033),  # 1
    (INF, -15.0, "mirror"),
    (INF, -5.0, None),
    (-1788.71639, -29.0, 1.56033),
    (419.30758, -0.0972, None),  # 5
    (-310.64095, -33.0, 1.56033),
    (-2807.83665, -152.548704, None),
    (287.16506, -27.0, 1.56033),
    (255.4824, -0.2, None),
    (-367.1481, -17.0, 1.56033),  # 10
    (-141.19742, -14.911131, None),
    (-398.90704, -19.0, 1.56033),
    (-608.94218, -18.6, None),
    (232.39912, -17.0, 1.56033),
    (1698.12647, -15.952383, None),  # 15
    (-327.74499, -25.0, 1.56033),
    (6237.96729, -61.535574, None),
    (166.40938, -18.0, 1.56033),
    (395.75289, -55.022688, None),
    (301.44131, 55.022688, "mirror"),  # 20
    (395.75289, 18.0, 1.56033),
    (166.40938, 61.535574, None),
    (6237.96729, 25.0, 1.56033),
    (-327.74499, 15.952383, None),
    (1698.12647, 17.0, 1.56033),  # 25
    (232.39912, 18.6, None),
    (-608.94218, 19.0, 1.56033),
    (-398.90704, 14.911131, None),
    (-141.19742, 17.0, 1.56033),
    (-367.1481, 0.2, None),  # 30
    (255.4824, 27.0, 1.56033),
    (287.16506, 152.548704, None),
    (-2807.83665, 33.0, 1.56033),
    (-310.64095, 0.0972, None),
    (419.30758, 29.0, 1.56033),  # 35
    (-1788.71639, 303.707152, None),
    (-20585.21661, 32.0, 1.56033),
    (-292.08517, 141.774594, None),
    (-331.57665, 21.0, 1.56033),
    (380.0, 6.239286, None),  # 40
    (615.03205, 45.0, 1.56033),
    (-350.96686, 195.254624, None),
    (-860.60392, 24.0, 1.56033),
    (277.65121, 2.310597, None),
    (304.3478, 56.0, 1.56033),  # 45
    (-515.18847, 46.552459, None),
    (INF, 18.195879, None),
    (226.73175, 25.0, 1.56033),
    (231.03852, 11.577787, None),
    (282.73561, 40.0, 1.56033),  # 50
    (-1674.49168, 4.412329, None),
    (169.98274, 48.0, 1.56033),
    (1665.64536, 63.416012, None),
    (124.88297, 33.0, 1.56033),
    (711.33878, 8.237993, None),  # 55
    (2405.86425, 12.0, 1.56033),
    (164.1705, 0.1, None),
    (117.66988, 45.0, 1.56033),
    (1593.84226, 6.0, None),  # 59
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6097537A/example-5")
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
