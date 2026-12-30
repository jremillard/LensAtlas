"""Simple camera lens with a diffractive surface, 36.14 mm, F/8, example 10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 0.00058651, 2.3985e-05, 2.0588e-06, 6.2312e-10),
    4: (0.0, -7.518e-08, 6.3634e-10, 6.5392e-10, -2.2491e-10),
    7: (0.0, 0.00034101, 2.2906e-05, -2.7705e-07, 3.6877e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.5, None),  # 1
    (7.87896, 2.38715, 1.63854),
    (20.16269, 0.93137, None),
    (-5.56618, 0.0, 1001.0),
    (-5.56608, 0.1, 1.52288),  # 5
    (-5.56608, 2.60967, 1.7495),
    (-8.18851, 33.18, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5978159A/example-10")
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
