"""Solid lens with a mirror, 27.0 mm, example 3. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.691289, 3.97193e-06, 5.70221e-09, -1.05669e-11, 3.94547e-14, -4.00744e-17, 0.0, 0.0),
    5: (-0.949416, -3.27734e-07, -8.65184e-10, -8.49632e-13, 5.73724e-15, -1.36542e-17, 3.27131e-20, -3.69174e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (25.3992, 13.973, 1.64769),  # 1
    (11.731, 9.537, 1.49782),
    (-52.0012, 17.96, 1.55332),
    (-59.4388, 1.0, None),
    (-76.3425, -1.0, "mirror"),  # 5
    (-59.4388, -17.96, 1.55332),
    (81.0118, -1.0, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11131838B2/example-3")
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
