"""Wide-angle lens, 4 elements, 0.354 mm, f/2.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.018  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 2.17621, -5.77792, 10.3676, 13.2289, -81.7297, 135.036),
    4: (-3.65468, -8.49863, -21.6459, 657.77, -3616.4, 6945.05, 0.0),
    5: (-1.01029, -17.361, 122.784, -2898.19, 28250.9, -72580.0, 0.0),
    9: (-18.5233, -57.9919, 2920.2, -91881.1, 1754870.0, -18131600.0, 76807900.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-0.6586, 0.086, 1.51),  # 1
    (INF, 0.2, 1.51),
    (INF, 0.1, 1.51),
    (0.2155, 0.113, None),
    (0.1879, 0.131, 1.51),  # 5
    (INF, 0.335, 1.51),
    (INF, 0.211, 1.51),
    (INF, 0.231, 1.51),
    (-0.2844, 0.131, None),
    (INF, 0.3, 1.51),  # 10
    (INF, 0.07989, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12455436B2/example-10")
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
