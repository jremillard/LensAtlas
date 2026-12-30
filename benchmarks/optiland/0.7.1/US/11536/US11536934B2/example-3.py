"""Camera lens, 13 elements, 34.99 mm, f/1.43. Optiland 0.7.1.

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
    7: (0.0, 4.36001e-07, -2.06434e-10, -2.27754e-12, 0.0),
    23: (0.0, -5.16339e-05, 4.44293e-08, -2.54784e-11, -7.78807e-13),
    24: (0.0, -1.58598e-05, 7.37115e-08, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (39.599, 1.5, 1.497),  # 1
    (23.672, 10.98, None),
    (111.506, 1.8, 1.437),
    (33.322, 8.78, None),
    (-93.458, 2.0, 1.80809),  # 5
    (76.2, 7.84, 1.88202),
    (-62.833, 5.0, None),
    (55.907, 4.63, 2.00069),
    (357.068, 2.0, None),
    (81.457, 10.0, 1.437),  # 10
    (-44.693, 2.0, 1.64769),
    (38.769, 4.0, None),
    (504.887, 7.66, 1.55032),
    (-34.964, 0.0, None),
    (INF, 2.0, None),  # 15
    (81.785, 1.5, 1.437),
    (32.826, 11.44, None),
    (28.62, 7.29, 1.72916),
    (-133.218, 2.0, None),
    (137.45, 2.0, 1.90366),  # 20
    (26.368, 6.22, 1.497),
    (-500.0, 10.43, None),
    (-26.788, 1.5, 1.497),
    (-121.313, 9.0, None),
    (INF, 1.6, 1.5168),  # 25
    (INF, 1.0, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11536934B2/example-3")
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
