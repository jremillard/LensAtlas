"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.435, 157.631 nm, table 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.157631  # um
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 4.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 1.96149e-11, 1.55956e-16, 8.12495e-22, 1.21311e-26),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 34.0, 1.559262),  # 1
    (INF, 0.0, None),
    (INF, 47.5563, 1.559262),
    (-140.686, 4.4547, None),
    (-117.667, 77.8, 1.559262),  # 5
    (-162.562, 1.5, None),
    (-528.689, 38.0, 1.559262),
    (-401.134, 1.5, None),
    (-1563.422, 38.0, 1.559262),
    (-2463.529, 303.189, None),  # 10
    (-544.406, -303.189, "mirror"),
    (-2463.529, -38.0, 1.559262),
    (-1563.422, -1.5, None),
    (-401.134, -38.0, 1.559262),
    (-528.689, -1.5, None),  # 15
    (-162.562, -77.8, 1.559262),
    (-117.667, -4.4547, None),
    (-140.686, -47.5563, 1.559262),
    (INF, 0.0, None),
    (INF, -34.0, 1.559262),  # 20
    (INF, -4.0, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6863403B2/table-6")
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
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
