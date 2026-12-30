"""Camera lens, 6 elements, 4.08 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00116007, -9.16717e-05, 7.47802e-06, -2.24845e-07),
    6: (0.0, -0.00109486, -0.000156204, -6.53646e-06, 0.0),
    8: (0.0, 0.00725776, -0.000541265, 0.000491543, -9.86432e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-17.308, 1.2, 1.497),  # 1
    (3.551, 6.0, None),
    (4.309, 2.2, 1.48749),
    (57.767, 0.5, None),
    (INF, 0.5, None),  # 5
    (3.909, 2.8, 1.497),
    (-3.3, 1.0, 1.583),
    (104.311, 1.0, None),
    (INF, 1.0, 1.51633),
    (INF, 0.01, None),  # 10
    (INF, 0.8, 1.51633),
    (INF, 2.79, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5774279A/example-16")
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
