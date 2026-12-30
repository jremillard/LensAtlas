"""Mirror telescope for heat radiation and radar at once, 508 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.5789, -9.414133e-10, 1.330177e-15, -1.777941e-19, 4.992598e-24),
    2: (-2.1952, -2.41471e-08, -2.694973e-11, -6.832912e-15, -3.041008e-18),
    3: (-1.6256, 3.55323e-08, -2.307166e-11, 4.22633e-16, -2.866938e-18),
    4: (-2.1952, -2.41471e-08, -2.694973e-11, -6.832912e-15, -3.041008e-18),
    5: (-0.9235, 1.722212e-06, 1.562672e-09, -1.615497e-12, 1.57902e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-569.96076, -215.50122, "mirror"),  # 1
    (176.10074, -4.86156, 2.4066),
    (511.27914, 4.86156, "mirror"),
    (176.10074, 80.29956, None),
    (38.1, 38.1, 2.4066),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6919988B2/embodiment")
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
print(json.dumps(out))
