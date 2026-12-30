"""Camera lens, 6 elements, 35.3 mm, f/3.5. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    13: (0.0, -0.0001866, 2.179e-05, -3.875e-07, 8.474e-09, -5.425e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (22.47, 2.83, 1.804),  # 1
    (-190.26, 0.69, None),
    (-36.3, 1.45, 1.62588),
    (22.67, 2.1, None),
    (-27.71, 2.34, 1.7725),  # 5
    (-18.98, 1.77, None),
    (INF, 3.52, None),
    (24.47, 2.4, 1.834),
    (-55.16, 1.17, None),
    (-23.66, 1.47, 1.72825),  # 10
    (29.58, 2.15, None),
    (-21.43, 3.39, 1.7725),
    (-13.83, 25.30148, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US4830474A/example-7")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
out["f_front"] = focal_length(build(ROWS[0:6], first=1))
print(json.dumps(out))
