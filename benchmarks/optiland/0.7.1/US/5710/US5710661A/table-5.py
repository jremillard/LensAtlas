"""Infrared panorama camera with a convex and a flat mirror, 3 to 5 µm, 360 degrees around, F/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-3.6846, 1.098427e-07, -6.507585e-12, 3.577287e-16, -2.195198e-20),
    4: (0.0, 2.410438e-06, -1.551227e-09, 1.554067e-12, -6.317443e-16),
    8: (0.0, 3.698039e-06, -4.152369e-09, 4.04644e-12, -1.756613e-15),
    12: (0.0, -1.411479e-05, 1.010757e-07, -6.708733e-10, 2.111344e-12),
    14: (0.0, 9.824823e-07, -1.01681e-08, -9.98415e-12, 2.237693e-13),
    16: (0.0, 6.102374e-06, 4.596928e-09, 1.913262e-10, -1.462943e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (25.48636, -57.23128, "mirror"),  # 1
    (INF, 149.06752, "mirror"),
    (159.96158, 12.7, 2.4332),
    (-62.35446, 6.60146, None),
    (-79.67472, 2.54, 1.4097),  # 5
    (47.0662, 102.62362, None),
    (130.09118, 12.7, 2.4332),
    (-79.375, 18.61566, None),
    (-32.13862, 2.54, 1.4097),
    (38.90772, 2.27838, None),  # 10
    (-124.99848, 2.54, 2.252),
    (73.69302, 50.44694, None),
    (34.23412, 5.08, 2.4332),
    (-111.42218, 1.23444, None),
    (-76.55814, 2.54, 2.252),  # 15
    (-1149.6421, 5.59816, None),
    (INF, 25.4, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5710661A/table-5")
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
out["bf"] = focus(lens)
print(json.dumps(out))
