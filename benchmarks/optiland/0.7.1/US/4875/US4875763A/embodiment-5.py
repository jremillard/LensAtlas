"""Projection television lens, 100 mm F/1.04, embodiment 5. Optiland 0.7.1.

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
DISTANCE = 932.2878  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -4.2084e-07, -2.7029e-11, -3.6641e-14, 1.0107e-17, -1.6601e-21),
    7: (0.0, -3.9019e-06, 3.7529e-09, -2.1798e-12, 6.3317e-16, -6.1533e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (110.68, 18.1, 1.491),  # 1
    (487.74, 11.6, None),
    (108.21, 8.61, 1.491),
    (90.33, 22.15, None),
    (149.03, 20.96, 1.62),  # 5
    (-116.3, 70.68, None),
    (-55.86, 4.56, 1.491),
    (INF, 8.01, 1.41),
    (INF, 6.38, 1.536),
    (INF, 0.0, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4875763A/embodiment-5")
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
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
