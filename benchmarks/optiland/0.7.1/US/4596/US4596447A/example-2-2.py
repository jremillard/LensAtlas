"""Camera lens, 6 elements, 141.201 mm, f/4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    11: (0.0, 2.4534e-05, 3.7886e-06, 1.5472e-06, 4.3182e-07, -5.7912e-08, 2.0033e-09, 2.7239e-10, -1.1801e-11, -1.0822e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (31.2, 10.15, 1.7725),  # 1
    (99.31, 4.55, None),
    (-149.5, 2.45, 1.80518),
    (44.54, 6.91, None),
    (87.02, 10.96, 1.70154),  # 5
    (-61.93, 7.45, None),
    (339.45, 7.11, 1.5927),
    (-20.71, 2.45, 1.804),
    (-1866.87, 3.1, None),
    (INF, 11.19, None),  # 10
    (-21.6, 2.45, 1.49171),
    (-33.69, 53.099, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4596447A/example-2-2")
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
