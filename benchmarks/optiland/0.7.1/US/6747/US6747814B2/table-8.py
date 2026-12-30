"""Camera lens, 5 elements, 5.96 mm, f/3.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-0.04134, -0.00123947, 3.51236e-05, 3.55366e-06, 4.5074e-07),
    10: (36.83534, -0.000389469, -2.89693e-05, 1.17216e-05, -3.75712e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.101, 0.85, 1.6968),  # 1
    (3.302, 0.4, None),
    (15.835, 1.7, 1.84666),
    (-9.729, 0.6, None),
    (INF, 1.1, None),  # 5
    (-3.302, 0.7, 1.84666),
    (7.605, 2.5, 1.7433),
    (-3.557, 0.15, None),
    (9.835, 1.9, 1.60602),
    (-36.51, 5.037, None),  # 10
    (INF, 2.254, 1.5168),
    (INF, 1.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6747814B2/table-8")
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
