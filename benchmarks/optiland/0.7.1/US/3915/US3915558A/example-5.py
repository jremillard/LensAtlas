"""Camera lens, 9 elements, 1 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    10: (-1.0, -0.9081288, 0.1290644),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.171, 0.066, 1.623),  # 1
    (0.783, 0.194, None),
    (2.351, 0.102, 1.617),
    (1.426, 0.293, None),
    (1.253, 0.539, 1.713),  # 5
    (-0.795, 0.066, 1.749),
    (-1.688, 0.002, None),
    (0.777, 0.173, 1.731),
    (0.916, 0.216, None),
    (-4.71, 0.05, 1.461),  # 10
    (0.968, 0.167, None),
    (-1.31, 0.05, 1.847),
    (1.31, 0.2, 1.788),
    (-0.979, 0.002, None),
    (6.916, 0.11, 1.788),  # 15
    (-1.6943, 0.98739, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3915558A/example-5")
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
