"""Wide-angle lens with a diffractive surface, 2 elements, 5.1506 mm, f/2.8. Optiland 0.7.1.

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
    1: (0.0, 0.0012001, -1.8605e-05, -2.0195e-06, 2.1873e-07),
    4: (0.0, -0.002155, -0.00018918, 8.5214e-06, 2.5258e-08),
    6: (0.0, 3.4561e-07, -2.4669e-08, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.1305, 0.8, 1.49241),  # 1
    (3.106, 6.5548, None),
    (INF, 2.7536, None),
    (19.8757, 3.0691, 1.49241),
    (-4.5079, 0.0, 1001.0),  # 5
    (-4.507709, 5.0, None),
    (INF, 1.6, 1.51633),
    (INF, 2.02, 1.51633),
    (INF, 1.6, None),
    (INF, 0.75, 1.48749),  # 10
    (INF, 1.7126, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5978158A/example-15")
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
