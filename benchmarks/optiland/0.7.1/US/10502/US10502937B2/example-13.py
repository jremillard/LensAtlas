"""Zoom lens, 13 elements, 3.92 to 55.46 mm, f/1.633 to 3.635. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.2  # no value depends on it

POSITIONS = {  # d6, d12, d13, d18, d20, d25
    1: (0.7, 38.905, 24.352, 1.892, 3.458, 6.059759),
    2: (20.317, 19.288, 5.053, 8.146, 16.503, 6.059356),
    3: (38.205, 1.4, 1.2, 21.502, 7.0, 6.063251),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (0.0, 0.0001592, -4.6919e-06, 6.0308e-08, -4.396e-10, 1.4688e-12),
    10: (0.0, 5.2509e-05, -4.9113e-06, 6.0347e-08, -4.1628e-10, 1.309e-12),
    14: (0.0, -1.0088e-06, -3.7363e-07, 8.4108e-09, -1.571e-10, 1.1456e-12),
    15: (0.0, 2.0274e-05, -4.3298e-07, 1.0041e-08, -2.0972e-10, 1.7329e-12),
    19: (0.0, 0.0001488, -6.9569e-06, 2.4539e-07, -4.6265e-09, 4.5653e-11),
    20: (0.0, 0.00014158, -1.0238e-05, 3.9174e-07, -8.3616e-09, 8.9175e-11),
    21: (0.0, 4.2184e-05, -1.9187e-06, 2.8465e-08, -3.7643e-10, -3.9956e-13),
    22: (0.0, 0.00011645, -2.3843e-06, 4.2751e-08, -7.9965e-10, 3.5203e-12),
}  # fmt: skip


def rows(d6, d12, d13, d18, d20, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (96.456, 1.589, 1.92119),  # 1
        (33.488, 0.413, None),
        (34.295, 6.8, 1.51633),
        (217.717, 0.25, None),
        (41.416, 4.764, 1.91082),  # 5
        (346.391, d6, None),
        (371.527, 0.95, 1.788),
        (10.9, 5.8, None),
        (-189.736, 0.8, 1.85135),
        (15.416, 4.653, None),  # 10
        (43.038, 2.769, 1.92286),
        (-130.0, d12, None),
        (INF, d13, None),
        (21.109, 4.279, 1.8061),
        (-580.407, 5.759, None),  # 15
        (25.99, 0.65, 1.85478),
        (10.515, 5.15, 1.497),
        (-31.477, d18, None),
        (-47.449, 0.898, 1.58313),
        (12.359, d20, None),  # 20
        (13.38, 3.8, 1.58313),
        (-400.0, 3.558, None),
        (18.929, 0.6, 2.001),
        (8.4, 6.414, 1.618),
        (-26.14, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10502937B2/example-13")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
