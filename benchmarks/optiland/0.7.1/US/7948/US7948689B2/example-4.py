"""Miniature camera lens, 2 elements, 2.79 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.996429
DISTANCE = 1000.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-10.7358, 1.73273, -5.80219, 17.0399, -24.5096, 10.6381, 0.0, 0.0),
    4: (-1.53715, 0.414571, -0.207395, 4.5799, -7.3862, 1.7247, 147.36, -306.202),
    5: (-30.0, -0.214136, -0.387589, 1.64859, -3.95328, 2.66324, 0.0, 0.0),
    6: (-30.0, -0.0269672, -0.0145954, -0.0172602, 0.0115055, -0.00274164, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.05, None),  # 1
    (INF, -0.14, None),
    (0.894, 0.634, 1.61154),
    (1.504, 0.524, None),
    (-10.958, 1.354, 1.61154),  # 5
    (-120.384, 0.202, None),
    (INF, 0.5, 1.51633),
    (INF, 0.111, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7948689B2/example-4")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["f_e1"] = focal_length(build(ROWS[2:4], first=3))
out["f_e2"] = focal_length(build(ROWS[4:6], first=5))
lens = build(ROWS, angle=31.184)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
