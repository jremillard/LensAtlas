"""Wide-angle lens with a diffractive surface, 3 elements, 4.9168 mm, f/2.8. Optiland 0.7.1.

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
    1: (0.0, 0.00043275, 5.6071e-05, -4.7597e-06, 1.7171e-07),
    5: (0.0, 0.00096, 1.9302e-05, -1.6553e-05, 1.9197e-06),
    8: (0.0, 8.8415e-08, 9.8677e-09, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.0309, 1.8462, 1.49241),  # 1
    (2.7023, 5.2608, None),
    (INF, 1.0005, None),
    (18.6613, 3.1381, 1.49241),
    (-5.1819, 2.3912, None),  # 5
    (19.9615, 3.0885, 1.49241),
    (-19.1145, 0.0, 1001.0),
    (-19.108346, 1.5465, None),
    (INF, 1.6, 1.51633),
    (INF, 2.02, 1.51633),  # 10
    (INF, 1.6, None),
    (INF, 0.75, 1.48749),
    (INF, 0.9392, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5978158A/example-10")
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
