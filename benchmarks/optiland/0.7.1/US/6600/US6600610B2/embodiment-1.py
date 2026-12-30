"""Camera lens, 5 elements, 100 mm, f/3.3. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.375363, -9.7191e-08, -4.9404e-10, 5.7848e-15, 1.446e-19),
    7: (0.083701, 3.2285e-06, -5.4738e-10, -6.6051e-15, 1.08e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (59.3458, 2.5119, 1.63854),  # 1
    (34.1511, 8.1368, None),
    (30.4997, 10.2124, 1.49023),
    (80.2878, 23.938, None),
    (INF, 12.5593, None),  # 5
    (-23.6408, 2.7555, 1.58364),
    (-732.0813, 0.2713, None),
    (275.4438, 10.0474, 1.77252),
    (-31.1175, 0.4421, None),
    (44.9519, 9.4948, 1.80236),  # 10
    (39.4177, 84.10159, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6600610B2/embodiment-1")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
