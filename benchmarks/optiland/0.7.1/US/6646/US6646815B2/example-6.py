"""Zoom lens, 8 elements, 5.42 to 10.3 mm, f/2.9 to 3.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.27  # no value depends on it

POSITIONS = {  # d5, d13, d15, d17
    1: (11.583, 2.798, 1.1918, 1.298873),
    2: (6.5829, 4.8643, 1.3266, 1.297254),
    3: (1.9438, 6.9381, 2.1946, 1.293909),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-2.812, 0.00073961, 0.00063091, -0.00041788, 6.9553e-05),
    8: (-2.812, 0.00073961, 0.00063091, -0.00041788, 6.9553e-05),
}  # fmt: skip


def rows(d5, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (20.278, 1.0, 1.883),  # 1
        (9.336, 1.96, None),
        (-396.301, 0.6, 1.516),
        (7.975, 1.6, 1.847),
        (15.834, d5, None),  # 5
        (INF, 0.5, None),
        (5.137, 1.22, 1.806),
        (-22.737, 0.2, None),
        (10.276, 1.1, 1.773),
        (-32.327, 0.8, 1.847),  # 10
        (3.166, 0.95, None),
        (-4.736, 1.0, 1.816),
        (-4.48, d13, None),
        (33.559, 1.5, 1.729),
        (-9.983, d15, None),  # 15
        (INF, 2.7, 1.516),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6646815B2/example-6")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_group1"] = focal_length(build(table[0:5], first=1))
out["f_group2"] = focal_length(build(table[6:13], first=7))
out["f_group3"] = focal_length(build(table[13:15], first=14))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
