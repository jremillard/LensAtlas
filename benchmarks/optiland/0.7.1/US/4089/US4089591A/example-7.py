"""Camera lens, 8 elements, 1 mm, f/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    8: (-1.0, -1.0646064, -0.66980636),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.89009, 0.064575, 1.56873),  # 1
    (0.98899, 0.575133, None),
    (1.6018, 0.309137, 1.78443),
    (-2.86893, 0.002748, None),
    (0.90087, 0.273415, 1.689),  # 5
    (-5.1017, 0.212961, 1.7847),
    (0.82618, 0.229449, None),
    (-28.30325, 0.054133, 1.54814),
    (0.9963, 0.148386, None),
    (-0.77446, 0.032975, 1.7408),  # 10
    (1.18404, 0.197848, 1.78831),
    (-0.79703, 0.002748, None),
    (1.34773, 0.122281, 1.78831),
    (-2.12082, 0.73079, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4089591A/example-7")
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
