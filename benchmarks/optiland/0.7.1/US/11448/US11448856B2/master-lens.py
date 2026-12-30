"""Camera lens, 6 elements, 24.5 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (0.0, -5.24174e-05, 5.25723e-08, -3.53661e-09, 3.36031e-11, -1.48386e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (23.706, 2.83, 1.91082),  # 1
    (63.184, 0.25, None),
    (22.266, 0.9, 1.48749),
    (7.213, 4.0, None),
    (INF, 3.26, None),  # 5
    (INF, 3.24, None),
    (-16.321, 4.82, 1.6968),
    (-8.4, 0.8, 1.8061),
    (-36.438, 0.2, None),
    (227.537, 4.39, 1.59522),  # 10
    (-15.547, 0.9, None),
    (-34.842, 3.55, 1.58313),
    (-15.035, 35.68, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11448856B2/master-lens")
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
