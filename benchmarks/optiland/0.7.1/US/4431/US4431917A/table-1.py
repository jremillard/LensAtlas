"""Compact infrared telescope lens with two mirrors and a relay, 203 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A6, A8, A10
    3: (-0.76482, 0.0, 0.0, 0.0),
    4: (-4.05731, 8.78183e-08, -3.80453e-12, -5.47686e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (57.15, 2.54, 2.212),  # 1
    (54.61, 42.672, None),
    (-96.774, -39.624, "mirror"),
    (-33.81756, 27.61234, "mirror"),
    (-6.09854, 1.6002, 2.607),  # 5
    (-5.1562, 0.54102, None),
    (8.2296, 1.27, 2.212),
    (4.56692, 5.66166, None),
    (33.7947, 2.159, 2.607),
    (-17.27454, 6.99516, None),  # 10
    (INF, 1.016, 4.004),
    (INF, 1.524, None),
    (INF, 1.016, 4.004),
    (INF, 10.414, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4431917A/table-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^2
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


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
