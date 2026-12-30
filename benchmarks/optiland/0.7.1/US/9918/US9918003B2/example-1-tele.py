"""Camera lens, 6 elements, 15 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 5.20833

ASPHERES = {  # surface: K, A4, A6
    1: (-90.0, 3.25623e-05, 1.37046e-05),
    2: (65.4916, 0.000961894, 1.97095e-05),
    3: (-0.520341, 0.00282359, 1.62204e-05),
    4: (-10.7451, 0.0013561, -1.75272e-05),
    5: (9.36306, 0.00365867, 0.000357432),
    6: (-16.9149, 0.00112483, 0.000625155),
    8: (-0.638373, -0.00354965, 1.25622e-06),
    9: (-0.928207, -0.00183232, -0.00015822),
    10: (0.603894, 0.00113103, 4.35985e-05),
    11: (-8.36796, 0.000948431, -5.05453e-05),
    12: (-2.24043, -0.000907528, 9.61281e-07),
    13: (6.10242, -0.0026001, 1.92825e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (36.807, 1.3, 1.62041),  # 1
    (-41.677, 2.67, None),
    (8.27, 1.4, 1.5924),
    (-7.91, 0.5, None),
    (-9.885, 0.8, 1.80518),  # 5
    (-54.358, 0.1, None),
    (INF, 0.1, None),
    (5.124, 1.2, 1.64),
    (2.412, 3.48, None),
    (10.272, 1.8, 1.5924),  # 10
    (16.743, 0.5, None),
    (9.281, 1.0, 1.84666),
    (10.176, 3.062525, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US9918003B2/example-1-tele")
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
lens = build(ROWS, angle=14.48)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
