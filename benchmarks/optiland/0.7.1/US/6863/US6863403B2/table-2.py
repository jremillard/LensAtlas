"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.435, 248.34 nm, table 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.24834  # um
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 5.4824  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 5.90655e-12, 8.61447e-17, 5.86675e-22, 8.42714e-27),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 34.0, 1.46791),  # 1
    (INF, 0.0, None),
    (INF, 28.3056, 1.46791),
    (-114.898, 4.4701, None),
    (-101.751, 77.8, 1.5084),  # 5
    (-145.446, 1.6688, None),
    (-647.352, 38.0, 1.46791),
    (-447.517, 1.5, None),
    (-1817.472, 38.0, 1.5084),
    (-5113.783, 310.7731, None),  # 10
    (-531.928, -310.7731, "mirror"),
    (-5113.783, -38.0, 1.5084),
    (-1817.472, -1.5, None),
    (-447.517, -38.0, 1.46791),
    (-647.352, -1.6688, None),  # 15
    (-145.446, -77.8, 1.5084),
    (-101.751, -4.4701, None),
    (-114.898, -28.3056, 1.46791),
    (INF, 0.0, None),
    (INF, -34.0, 1.46791),  # 20
    (INF, -5.4824, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6863403B2/table-2")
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
