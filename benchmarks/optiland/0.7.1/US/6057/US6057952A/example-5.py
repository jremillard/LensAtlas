"""Scanning confocal objective with two mirrors for an endoscope, example 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.011  # no value depends on it
DISTANCE = 1.5318  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.3191, -0.19447, 0.10917, -0.2164, 0.12528, 0.0, 0.0, 0.0),
    4: (-0.3191, -0.19447, 0.10917, -0.2164, 0.12528, 0.0, 0.0, 0.0),
    6: (0.0, 0.24212, -0.02607, 0.0, 0.0, 0.0, 0.24212, -0.02607),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.0055, -1.5318, "mirror"),  # 1
    (INF, 1.5318, "mirror"),
    (INF, 0.0, None),
    (1.0055, 0.4, 1.56188),
    (-133.1884, 0.55, 1.51462),  # 5
    (-1.1624, 1.308, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6057952A/example-5")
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


out = {}
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
