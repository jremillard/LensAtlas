"""Solid lens with a mirror, 27.0 mm, example 2. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.227421, 1.17917e-06, 1.4894e-09, 5.63951e-13, 1.66412e-15, 0.0),
    5: (-1.35136, 4.99534e-07, -1.59303e-09, -7.3239e-12, 5.10788e-14, -1.19504e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (24.3155, 12.0, 1.92119),  # 1
    (11.8959, 9.346, 1.6779),
    (15.8236, 12.0, 1.60863),
    (90.0982, 6.562, 1.62041),
    (-77.9645, -6.562, "mirror"),  # 5
    (90.0982, -10.0, 1.60863),
    (100.1456, -1.0, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11131838B2/example-2")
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
lens = build(ROWS)
out["image"] = focus(lens)
out["f"] = None  # this program cannot calculate it
print(json.dumps(out))
