"""Projection television lens with liquid cooling, 100 mm F/0.99, embodiment 4. Optiland 0.7.1.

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
DISTANCE = 853.7553  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.799251, -2.1961e-07, 7.16297e-12, -2.3349e-14, 5.80384e-18),
    2: (0.0, -1.008e-08, -1.43379e-11, -2.5458e-15, 3.34299e-18),
    5: (-3.38508, -4.20336e-06, 1.45394e-09, -5.41178e-13, 9.64214e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (103.298, 17.14, 1.494),  # 1
    (-401.761, 66.51, None),
    (184.627, 13.62, 1.662),
    (-152.382, 48.55, None),
    (-41.724, 3.52, 1.494),  # 5
    (INF, 6.68, 1.4),
    (INF, 9.93, 1.507),
    (-2065.512, 0.0, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4753519A/embodiment-4")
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
