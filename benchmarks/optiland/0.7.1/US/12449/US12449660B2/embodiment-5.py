"""Headset eyepiece, 4 elements, 25.68 to 24.47 mm. Optiland 0.7.1.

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

POSITIONS = {  # d3, d20
    1: (4.894, 1.47),
    2: (0.313, 6.05),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, -7.5329e-05, 1.0051e-06, -1.0763e-08, 7.5462e-11, -3.1805e-13, 7.3497e-16, -6.9463e-19),
    3: (0.0, -8.0259e-05, 5.4774e-07, -3.1739e-09, 8.1268e-12, 1.9052e-14, -1.622e-16, 2.9328e-19),
    9: (0.0, -1.8143e-05, 8.0901e-08, -1.5464e-10, 1.0871e-13, 0.0, 0.0, 0.0),
    10: (-28.052, -1.6694e-06, 3.5104e-09, -1.345e-11, 4.179e-14, -1.1662e-16, 1.7532e-19, -1.0049e-22),
    11: (0.0, -1.8143e-05, 8.0901e-08, -1.5464e-10, 1.0871e-13, 0.0, 0.0, 0.0),
    19: (0.0, -1.8143e-05, 8.0901e-08, -1.5464e-10, 1.0871e-13, 0.0, 0.0, 0.0),
    20: (-28.052, -1.6694e-06, 3.5104e-09, -1.345e-11, 4.179e-14, -1.1662e-16, 1.7532e-19, -1.0049e-22),
}  # fmt: skip


def rows(d3, d20):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (INF, 12.0, None),  # 1
        (72.364, 5.435, 1.545),
        (-109.387, d3, None),
        (INF, 0.1, 1.533),
        (INF, 0.1, 1.533),  # 5
        (INF, 0.1, 1.533),
        (INF, 1.87, 1.657),
        (200.0, 8.171, 1.545),
        (-86.218, 1.88, 1.657),
        (-95.645, -1.88, "mirror"),  # 10
        (-86.218, -8.171, 1.545),
        (200.0, -1.87, 1.657),
        (INF, -0.1, 1.533),
        (INF, -0.1, 1.533),
        (INF, 0.1, "mirror"),  # 15
        (INF, 0.1, 1.533),
        (INF, 1.87, 1.657),
        (200.0, 8.171, 1.545),
        (-86.218, 1.88, 1.657),
        (-95.645, d20, None),  # 20
        (INF, 0.1, 1.533),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12449660B2/embodiment-5")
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


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
