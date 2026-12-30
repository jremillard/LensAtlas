"""Zoom lens, 5 elements, 100 to 279.72 mm, f/3.1 to 4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10
    1: (412.98, 235.17),
    2: (51.7453, 422.93),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.3213135, 1.155903e-08, -4.872768e-13, 6.174349e-18, 1.443784e-23),
    2: (-1.2735398, 1.613001e-07, 8.066306e-13, 5.609367e-19, 2.241208e-25),
    6: (0.1813229, -4.08095e-08, -2.6688e-13, -5.0528e-17, 1.286322e-21),
    7: (-4.066589, 6.657373e-08, 2.052605e-12, 4.855623e-17, 2.086729e-21),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (4185.409, 29.8, 1.50842),  # 1
        (81.763, 85.57, None),
        (163.769, 32.91, 1.76181),
        (216.153, d4, None),
        (INF, 19.94, None),  # 5
        (118.49, 46.42, 1.50842),
        (-509.921, 31.35, None),
        (INF, 16.98, 1.834),
        (92.971, 64.61, 1.48749),
        (-184.66, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6967783B2/embodiment-2")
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
            material=IdealMaterial(index) if index else "air",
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
table = rows(*POSITIONS[1])
lens = build(table)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["bf_2"] = focus(lens)
print(json.dumps(out))
