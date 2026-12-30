"""Zoom lens, 6 elements, 37.99 to 102 mm, f/3.8 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d12
    1: (2.0, 14.6, 8.5),
    2: (8.36, 8.24, 24.29),
    3: (13.6, 3.0, 53.68),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -0.00020748329, -2.6813269e-06, 0.0),
    7: (0.0, 0.00022180924, 3.1810508e-06, 0.0),
    9: (0.0, 5.0355359e-05, 1.0192653e-07, 5.3810163e-10),
}  # fmt: skip


def rows(d4, d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-46.849, 1.5, 1.834),  # 1
        (-120.146, 0.2, None),
        (22.585, 4.92, 1.48749),
        (-126.251, d4, None),
        (27.245, 2.5, 1.834),  # 5
        (12.806, 1.41, None),
        (213.136, 6.88, 1.62299),
        (-12.198, d8, None),
        (-22.397, 3.03, 1.48749),
        (-21.089, 2.85, None),  # 10
        (-12.899, 1.25, 1.56907),
        (-468.504, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5260833A/example-1")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
