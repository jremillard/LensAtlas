"""Camera zoom lens, 3 elements, 28.839 to 44.8 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (7.87, 1.84, 26.304),
    2: (1.5, 13.04, 25.788),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (173.0964, 0.00013133, -2.1613e-08, 1.2e-10),
    2: (-7.64534, 0.000385144, -4.3724e-08, -4.3818e-12),
    3: (0.35426, -2.59249e-05, 6.2163e-11, -6.6749e-16),
    4: (1.54619, 0.00121285, 0.0001477702, 1.6323e-12),
    5: (0.0, -5.25263e-06, -3.48594e-08, 8.0644e-12),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 6: radius, thickness, index."""
    return [
        (-118.73, 1.5, 1.49023),  # 1
        (17.309, d2, None),
        (5.318, 3.68, 1.49023),
        (9.915, d4, None),
        (15.631, 2.0, 1.49023),  # 5
        (15.932, d6, None),  # 6
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5357374A/embodiment-2")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
