"""Wide-angle lens with a diffractive surface, 3 elements, 5.0001 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00077177, 0.00010372, -8.116e-06, 1.1585e-06),
    8: (0.0, 4.7317e-07, 9.2576e-09, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.4818, 1.4811, 1.49241),  # 1
    (2.1244, 3.4094, None),
    (INF, 0.9686, None),
    (-13.4317, 1.808, 1.84666),
    (-5.5042, 1.036, None),  # 5
    (61.4615, 3.7542, 1.58423),
    (-7.8046, 0.0, 1001.0),
    (-7.8027, 1.0, None),
    (INF, 1.6, 1.51633),
    (INF, 2.02, 1.51633),  # 10
    (INF, 1.6, None),
    (INF, 0.75, 1.48749),
    (INF, 0.95, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5978158A/example-13")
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
