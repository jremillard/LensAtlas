"""Catadioptric lithography lens for 248 nm, 4 times smaller, NA 0.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.2484  # um
STOP = 23
EPD = 1.0  # no value depends on it
DISTANCE = 63.3853  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, -4.32261e-10, 3.50228e-14, 7.13264e-19, 2.73587e-22),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-183.5661, 17.0, 1.50833),  # 1
    (-215.7867, 46.6205, None),
    (-601.1535, 21.4839, 1.50833),
    (-230.9702, 68.8075, None),
    (-195.1255, 15.0, 1.50833),  # 5
    (-345.451, 3.0, None),
    (435.8058, 24.9351, 1.50833),
    (-1045.1785, 130.0, None),
    (INF, -64.5, "mirror"),
    (-210.791, -43.1418, 1.50833),  # 10
    (380.1625, -15.8065, None),
    (300.1724, -12.0, 1.50833),
    (-123.4555, -3.8871, None),
    (-126.8951, -41.3263, 1.50833),
    (972.6391, -1.5, None),  # 15
    (-626.4905, -12.0, 1.50833),
    (-116.6456, -31.8384, None),
    (INF, -74.0, 1.50833),
    (INF, 74.0, "mirror"),
    (INF, 2.0, None),  # 20
    (INF, 6.0, 1.50833),
    (INF, 14.4638, None),
    (-300.6488001106, -14.4638, "mirror"),
    (INF, -6.0, 1.50833),
    (INF, -2.0, None),  # 25
    (INF, -74.0, 1.50833),
    (INF, -61.0, 1.50833),
    (INF, -2.0, None),
    (INF, -4.5, 1.50833),
    (INF, -1.2, None),  # 30
    (-157.8776, -13.7501, 1.50833),
    (2282.2178, -1.2, None),
    (-94.0059, -13.485, 1.50833),
    (-466.6659, -1.2, None),
    (-147.2485, -22.2075, 1.50833),  # 35
    (-77.8924, -3.2091, None),
    (-159.288, -13.8321, 1.50833),
    (-519.485, -0.2, None),
    (-129.3683, -6.15, 1.50833),
    (-426.735, -4.0, None),  # 40
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5537260A/table-4")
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
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
out["bf"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
