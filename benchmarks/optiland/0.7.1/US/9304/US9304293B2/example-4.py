"""Camera lens, 4 elements, 1.115 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.387153

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18
    1: (1.4539, -0.724831, 5.42784, -9.58421, -133.157, 0.0, 2636.4, 0.0, -37332.1, 0.0, 224055.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-100.86, 1.64973, 2.31647, 0.0, 44.976, 0.0, -1971.83, 0.0, 12390.4, 0.0, 249476.0, 0.0, 955310.0, 0.0, -25972800.0, 0.0, -357101000.0),
    5: (-35.0689, 0.0, -0.367584, 0.0, -30.5948, 0.0, 593.69, 0.0, -5982.07, 0.0, 33128.8, 0.0, -93123.1, 0.0, 104191.0, 0.0, 0.0),
    8: (3.08075, 0.0, -1.31342, 0.0, -4.36704, 0.0, 35.2088, 0.0, -127.175, 0.0, 100.962, 0.0, 254.701, 0.0, -305.267, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.463, 0.1392, 1.56587),  # 1
    (INF, 0.205, 1.5169),
    (INF, 0.05, 1.56494),
    (0.7131, 0.1934, None),
    (1.0165, 0.0733, 1.56587),  # 5
    (INF, 0.1, 1.5169),
    (INF, 0.1489, 1.51617),
    (1.9846, 0.0851, None),
    (INF, 0.4, 1.4714),
    (INF, 0.0337, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US9304293B2/example-4")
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
# From surface 8, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[7:-1])
lens = build(ROWS, angle=32.1768)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
