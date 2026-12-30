"""Lithography lens with four mirrors on one axis for 157 nm, NA 0.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.15763  # um
STOP = 25
EPD = 1.0  # no value depends on it
DISTANCE = 25.2  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-2.656682, -3.26647e-09, 3.31705e-15, 1.10206e-19, 1.29992e-24, -2.53028e-28, 9.35671e-33),
    8: (-0.078203, 6.35412e-10, 8.00651e-15, -1.44355e-22, 1.7106e-22, -1.50405e-26, 1.14525e-30),
    14: (0.35256, 1.35966e-09, 1.05253e-14, 1.92267e-19, -2.06356e-24, 4.92049e-29, -1.57593e-34),
    15: (2.66403, 2.15234e-08, 1.06546e-12, 4.92342e-17, 4.68147e-21, -2.57647e-25, 4.14796e-29),
    17: (0.0, -5.53325e-08, -9.37309e-13, -4.76822e-17, 1.73905e-21, -8.33857e-25, 6.19058e-29),
    26: (-18.719562, -2.8321e-08, -4.33536e-12, 7.27966e-17, -2.00778e-20, 1.32891e-24, -1.18097e-28),
    39: (-82.756787, 6.75698e-08, -1.84335e-12, -6.61293e-16, 5.23702e-19, -1.6983e-22, 2.30534e-26),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (272.04659, 17.967063, 1.5593),  # 1
    (430.38693, 376.060423, None),
    (-910.28297, -343.728468, "mirror"),
    (204.19199, -5.25, 1.5593),
    (626.80115, -14.709764, None),  # 5
    (180.8011, -5.25, 1.5593),
    (409.96989, -7.122191, None),
    (237.40886, 7.122191, "mirror"),
    (409.96989, 5.25, 1.5593),
    (180.8011, 14.709764, None),  # 10
    (626.80115, 5.25, 1.5593),
    (204.19199, 524.917809, None),
    (INF, 168.980933, None),
    (-356.49533, -146.457429, "mirror"),
    (-228.54533, 146.457429, "mirror"),  # 15
    (INF, 16.484112, None),
    (875.73752, 21.0, 1.5593),
    (156.88423, 13.188039, None),
    (389.92251, 36.4, 1.5593),
    (-337.07442, 11.141472, None),  # 20
    (185.85909, 23.538146, 1.5593),
    (753.09936, 18.669637, None),
    (-265.83545, 27.849147, 1.5593),
    (-173.6, 17.747312, None),
    (INF, 0.7, None),  # 25
    (391.12722, 28.0, 1.5593),
    (-638.43054, 7.256264, None),
    (-253.22318, 14.0, 1.5593),
    (-1245.0948, 0.7, None),
    (388.41418, 16.065985, 1.5593),  # 30
    (-8146.73218, 5.791929, None),
    (555.01025, 32.405007, 1.5593),
    (-244.5299, 0.7, None),
    (114.78165, 31.203164, 1.5593),
    (-1868.59832, 4.11297, None),  # 35
    (-453.05751, 11.2, 1.5593),
    (448.89716, 1.095042, None),
    (134.42314, 30.266428, 1.5593),
    (523.87075, 3.406381, None),
    (167.86417, 23.56117, 1.5593),  # 40
    (INF, 6.3, None),  # 41
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6636350B2/table-3")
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
