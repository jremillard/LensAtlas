"""Lithography lens for 193 nm with two mirrors, 4 times smaller, NA 0.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1933  # um
STOP = 18  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 75.1468  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 7.43561e-09, -2.30589e-13, -1.15168e-18, -7.53145e-23, 0.0),
    10: (3.26027, 8.5911e-09, 3.51935e-13, -1.00064e-16, 3.1817e-20, -4.89883e-24),
    13: (1.84047, 1.98825e-09, 5.56479e-14, 5.97091e-19, 4.92729e-23, -1.0346e-27),
    16: (0.0, -8.85983e-08, -2.00044e-12, -5.70861e-17, 4.56578e-23, -4.93085e-26),
    20: (0.0, -1.6138e-08, 1.53066e-13, 1.08604e-18, 3.19975e-22, -1.0108e-26),
    27: (0.0, 1.3833e-08, 1.94125e-13, -2.5886e-19, -1.96062e-23, 3.63539e-27),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-211.97583, 30.0, 1.5603261),  # 1
    (-354.80161, 35.347349, None),
    (-8888.21083, 38.0, 1.5603261),
    (-227.7996, 0.944905, None),
    (303.84978, 27.415767, 1.5603261),  # 5
    (237634.15996, 30.0, None),
    (INF, 214.776416, None),
    (-348.87932, 12.0, 1.5603261),
    (4267.07121, 5.579827, None),
    (-362.2491, -5.579827, "mirror"),  # 10
    (4267.07087, -12.0, 1.5603261),
    (-348.87932, -214.776416, None),
    (642.80918, 246.776416, "mirror"),
    (208.71115, 33.0, 1.5603261),
    (-2529.7293, 257.546203, None),  # 15
    (-1810.41832, 14.5, 1.5603261),
    (851.98207, 220.408225, None),
    (15200.59096, 30.0, 1.5603261),
    (-268.76515, 0.2, None),
    (434.96005, 36.013163, 1.5014548),  # 20
    (-345.83883, 10.489902, None),
    (-215.91874, 20.0, 1.5603261),
    (-619.95152, 0.2, None),
    (415.08345, 40.0, 1.5603261),
    (-1275.90912, 26.28809, None),  # 25
    (324.91386, 35.0, 1.5603261),
    (-740.00769, 5.214992, None),
    (140.9106, 34.0, 1.5603261),
    (1406.88948, 0.5, None),
    (355.40083, 17.506069, 1.5603261),  # 30
    (98.27403, 1.561573, None),
    (105.27944, 75.940555, 1.5603261),
    (1597.37798, 8.0, None),  # 33
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7079314B1/table-1")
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
