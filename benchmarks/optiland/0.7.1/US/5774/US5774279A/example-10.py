"""Camera lens, 5 elements, 3.32 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000369308, 1.55092e-05, -1.07714e-06, 2.70633e-08),
    7: (0.0, 0.00108415, -0.000259208, -8.24945e-06, 0.0),
    9: (0.0, -0.00343277, 0.000149724, 5.36412e-06, 0.0),
    10: (0.0, 0.00153915, 4.71653e-05, 1.64258e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (100.0, 1.2, 1.497),  # 1
    (3.13, 5.0, None),
    (INF, 1.7, 1.492),
    (INF, 4.3, None),
    (7.023, 2.4, 1.60311),  # 5
    (-7.023, 0.6, None),
    (-6.642, 1.0, 1.583),
    (-29.844, 0.2, None),
    (4.747, 2.6, 1.497),
    (-4.1, 0.2, None),  # 10
    (-5.268, 0.7, 1.84666),
    (96.82, 1.0, None),
    (INF, 0.8, 1.51633),
    (INF, 3.095396, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5774279A/example-10")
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
