"""Projection system with a curved mirror, 12 lenses, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.18  # no value depends on it
DISTANCE = 9.5  # of the object

POSITIONS = {  # d19, d23, d26
    1: (5.733, 13.81, -501.0),
    2: (4.0, 15.543, -409.575),
    3: (7.543, 12.0, -663.853),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    11: (-2.1049, -8.4817e-05, -1.6727e-07, 1.8335e-09, 4.7369e-12, 0.0, 0.0),
    12: (0.0, -9.375e-05, -3.1676e-07, 2.4164e-09, 0.0, 0.0, 0.0),
    16: (-1.0, -9.1711e-05, 9.9512e-08, 2.9916e-10, 2.4116e-12, 0.0, 0.0),
    17: (-2.1458, -3.9947e-05, 1.8057e-07, 1.9727e-10, 0.0, 0.0, 0.0),
    24: (90.0, -1.1945e-06, 5.5783e-09, 4.3827e-12, -1.3895e-14, 8.707e-18, 0.0),
    25: (0.0, -2.3623e-05, 3.0305e-08, -4.2316e-11, 4.4659e-14, -3.2202e-17, 1.0593e-20),
    26: (-1.0, 1.1034e-07, -4.4906e-11, -3.662e-15, 3.2666e-18, -7.5941e-22, 5.6487e-26),
}  # fmt: skip


def rows(d19, d23, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (INF, 25.91, 1.51633),  # 1
        (INF, 0.0, None),
        (28.524, 9.6, 1.497),
        (-72.313, 0.2, None),
        (32.478, 7.0, 1.497),  # 5
        (-87.794, 1.2, 1.84666),
        (147.781, 0.2, None),
        (22.334, 10.5, 1.48749),
        (-18.208, 1.2, 1.90366),
        (47.623, 0.7, None),  # 10
        (25.698, 3.0, 1.51633),
        (35.825, 6.0, None),
        (INF, 0.0, None),
        (28.025, 4.2, 1.84666),
        (-63.313, 3.4, None),  # 15
        (INF, 1.8, 1.8061),
        (24.186, 22.27, None),
        (71.585, 8.77, 1.51742),
        (-85.996, d19, None),
        (50.146, 8.215, 1.54072),  # 20
        (325.944, 5.905, None),
        (-66.464, 2.0, 1.84666),
        (-5402.499, d23, None),
        (-302.39, 2.8, 1.53116),
        (36.048, 115.087, None),  # 25
        (-57.279, d26, "mirror"),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9798125B2/example-4")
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
    index = -index  # an odd number of mirrors: the light runs backward
    return -value(y[1]) / (value(u[-2]) * index)


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
lens = build(table, distance=DISTANCE)
out["m_1"] = abs(magnification(lens))
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["m_2"] = abs(magnification(lens))
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["m_3"] = abs(magnification(lens))
print(json.dumps(out))
