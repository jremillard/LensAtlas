"""Wide-angle lens with a diffractive surface, 2 elements, 5.1998 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0062286, -0.00033614, 2.2964e-05, -5.8357e-07),
    2: (0.0, 0.0083847, -5.9485e-05, 8.4662e-06, 4.3637e-06),
    4: (0.0, -0.0014591, 6.0927e-05, -6.4239e-05, 8.9952e-06),
    6: (0.0, 4.3366e-07, -4.5855e-08, 1.9687e-09, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.0529, 0.8177, 1.52542),  # 1
    (4.1302, 7.7846, None),
    (INF, 2.1456, None),
    (11.5464, 2.0451, 1.52542),
    (-5.2476, 0.0, 1001.0),  # 5
    (-5.247278, 3.0, None),
    (INF, 1.6, 1.51633),
    (INF, 2.02, 1.51633),
    (INF, 1.6, None),
    (INF, 0.75, 1.48749),  # 10
    (INF, 1.2128, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5978158A/example-14")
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
