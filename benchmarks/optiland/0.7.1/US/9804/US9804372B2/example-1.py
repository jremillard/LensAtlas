"""Camera lens, 9 elements, 27.6 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.270572, -3.02643e-05, -1.33281e-07, -4.86336e-08, 7.53127e-10),
    13: (4.50041, -4.63832e-05, -1.90088e-07, 3.2956e-09, -2.10425e-11),
    14: (0.0859939, 7.73534e-05, -1.80446e-07, 4.46746e-09, -2.19319e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (22.258, 0.7, 1.55332),  # 1
    (7.383, 2.63, None),
    (-798.928, 1.05, 1.85478),
    (-38.938, 2.33, None),
    (-20.37, 0.6, 1.7725),  # 5
    (-33.581, 3.54, None),
    (INF, 5.66, None),
    (28.548, 2.56, 1.51823),
    (-30.856, 3.41, None),
    (-33.879, 0.7, 1.85478),  # 10
    (71.106, 2.22, 1.497),
    (-29.956, 0.15, None),
    (34.879, 3.36, 1.55332),
    (-14.663, 1.21, None),
    (91.971, 1.04, 1.92286),  # 15
    (-698.423, 0.7, 1.6968),
    (16.49, 39.32, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9804372B2/example-1")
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
