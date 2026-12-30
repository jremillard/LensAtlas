"""Camera lens, 8 elements, 1 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.480769

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-14.767, -0.358049, 1.89486, -1.616),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.44963, 0.04352, 1.5168),  # 1
    (0.58892, 0.56579, None),
    (1.15776, 0.13057, 1.816),
    (-23.9371, 0.0087, None),
    (1.1112, 0.17409, 1.816),  # 5
    (-0.98386, 0.04352, 1.6034),
    (0.72683, 0.15233, None),
    (INF, 0.21326, None),
    (-0.45306, 0.04352, 1.7283),
    (-8.79337, 0.15233, 1.713),  # 10
    (-0.58572, 0.0087, None),
    (-10.9935, 0.08705, 1.6935),
    (-1.42342, 0.37924, None),
    (2.61136, 0.12186, 1.5168),
    (-7.82505, 0.43221, None),  # 15
    (INF, 0.0692, 1.5168),
    (INF, 0.04352, None),
    (INF, 0.03047, 1.5168),
    (INF, 0.09749, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US9671586B2/example-1")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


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
out["bf"] = focus(lens)
lens = build(ROWS, angle=32.78)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
