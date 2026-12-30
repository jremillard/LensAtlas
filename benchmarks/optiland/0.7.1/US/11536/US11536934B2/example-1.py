"""Camera lens, 13 elements, 35 mm, f/1.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 4.07224e-07, -3.23862e-10, -1.3738e-12, 0.0),
    23: (0.0, -4.16203e-05, 3.02674e-08, 5.33482e-11, -9.11642e-13),
    24: (0.0, -1.05083e-05, 5.12526e-08, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (43.023, 1.5, 1.497),  # 1
    (25.527, 11.34, None),
    (127.985, 1.8, 1.437),
    (36.531, 9.07, None),
    (-98.026, 2.0, 1.80809),  # 5
    (136.852, 7.01, 1.88202),
    (-66.13, 5.0, None),
    (58.243, 4.57, 2.00069),
    (460.112, 2.0, None),
    (100.0, 10.0, 1.437),  # 10
    (-43.679, 2.0, 1.64769),
    (29.025, 4.0, None),
    (38.101, 11.74, 1.55032),
    (-42.169, 0.0, None),
    (INF, 2.0, None),  # 15
    (207.159, 1.5, 1.437),
    (28.646, 10.1, None),
    (30.139, 7.17, 1.72916),
    (-135.982, 2.0, None),
    (74.384, 2.0, 1.90366),  # 20
    (24.687, 6.21, 1.497),
    (-500.0, 10.48, None),
    (-25.008, 1.5, 1.497),
    (-200.217, 9.0, None),
    (INF, 1.6, 1.51633),  # 25
    (INF, 1.0, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11536934B2/example-1")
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
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[23:-1])
print(json.dumps(out))
