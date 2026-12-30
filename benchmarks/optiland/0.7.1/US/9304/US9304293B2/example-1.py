"""Camera lens, 3 elements, 1.151 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.399653

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18
    1: (1.65918, -0.787366, 5.83475, -12.3052, -142.136, 0.0, 3029.96, 0.0, -35745.1, 0.0, 143968.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-56.5823, 0.628068, 3.00129, 0.0, 77.4543, 0.0, -1995.21, 0.0, 8848.1, 0.0, 168638.0, 0.0, 264918.0, 0.0, -17517400.0, 0.0, -19987600.0),
    5: (-30.0, 0.0, -1.58845, 0.0, -29.9162, 0.0, 586.01, 0.0, -5968.98, 0.0, 33553.0, 0.0, -91225.6, 0.0, 93035.5, 0.0, 0.0),
    6: (-7.56873, 0.0, -0.851293, 0.0, -7.78094, 0.0, 38.4309, 0.0, -123.938, 0.0, 122.997, 0.0, 199.08, 0.0, -624.597, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.4873, 0.119, 1.56587),  # 1
    (INF, 0.3089, 1.5169),
    (INF, 0.05, 1.56494),
    (0.8057, 0.1591, None),
    (1.2157, 0.3045, 1.515),  # 5
    (2.5787, 0.0851, None),
    (INF, 0.35, 1.4714),
    (INF, 0.0676, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US9304293B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
# From surface 6, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[5:-1])
lens = build(ROWS, angle=30.1642)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
