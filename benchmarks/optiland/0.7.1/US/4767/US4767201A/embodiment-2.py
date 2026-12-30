"""Camera lens, 4 elements, 100 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    2: (0.0, -0.00557204, 0.0, 1.98838e-06, -6.33022e-08, 5.57988e-10, 3.93575e-11, 9.57151e-13, 1.75406e-14, 2.80037e-16),
    8: (0.0, 0.00239772, 0.0, -6.27124e-06, 8.70726e-07, -2.75923e-08, -2.01539e-10, 2.29204e-12, 7.1409e-13, 1.13852e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (25.387, 9.33, 1.6228),  # 1
    (44.798, 3.33, None),
    (-118.415, 2.67, 1.84666),
    (45.426, 3.0, None),
    (55.596, 5.67, 1.5927),  # 5
    (-53.948, 22.75, None),
    (-14.933, 3.33, 1.6968),
    (-18.723, 42.62, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4767201A/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^1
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
