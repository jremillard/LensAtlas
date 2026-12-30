"""Camera lens for endoscopes, 6 elements, 24.916 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 0.00043568, -7.4319e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 1.05, 1.51633),  # 1
    (INF, 9.8, 1.7725),
    (INF, 1.0, 1.56384),
    (989.0, 0.95, None),
    (INF, 1.0, None),  # 5
    (6.313, 2.0, 1.8061),
    (9.608, 2.4, None),
    (-15.401, 1.6, 1.64769),
    (5.922, 1.14, None),
    (INF, 1.66, None),  # 10
    (15.401, 2.6, 1.71999),
    (-33.158, 6.84, None),
    (25.441, 2.3, 1.64769),
    (9.231, 4.1, 1.51633),
    (-16.01, 18.63181, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5876327A/embodiment-5")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_front"] = focal_length(build(ROWS[5:12], first=6))
out["f_focus"] = focal_length(build(ROWS[12:15], first=13))
print(json.dumps(out))
