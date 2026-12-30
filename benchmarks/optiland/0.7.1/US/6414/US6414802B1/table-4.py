"""Compact plastic camera lens, f = 10 mm, F/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.5  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.025922, 0.002042, -0.000232, 0.000238),
    2: (0.0, 0.015826, -0.000156, 0.000365, -5.1713e-05),
    4: (0.0, 0.001478, -0.0005, 5.3849e-05, -1.3072e-06),
    5: (0.0, 0.003161, 0.001368, -0.000325, 2.6057e-05),
    6: (-1.0, 0.032196, -0.004592, 0.000323, -7.2973e-06),
    7: (0.0, 0.026643, -0.003928, 0.000316, -1.1361e-05),
    8: (0.0, -5.367e-05, 0.000288, -2.8108e-05, 4.8652e-07),
    9: (0.0, 0.002044, -0.000103, 1.4479e-05, -6.6382e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1.981542, 0.956852, 1.492067),  # 1
    (-2.437039, 0.094142, None),
    (INF, 2.527223, None),
    (4.55125, 3.503587, 1.492067),
    (-5.535989, 0.667224, None),  # 5
    (-2.557747, 0.517987, 1.590088),
    (-7722.9, 1.338772, None),
    (35.060881, 2.90445, 1.492067),
    (-4.739874, 3.277058, None),
    (INF, 1.0, 1.518721),  # 10
    (INF, 3.287032, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6414802B1/table-4")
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
