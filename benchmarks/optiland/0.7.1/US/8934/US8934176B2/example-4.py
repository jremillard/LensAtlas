"""Wide-angle lens, 10 elements, 6.9 mm, f/3.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.90608

ASPHERES = {  # surface: K, A4, A6, A8
    1: (10.2695, 6.5208e-08, 4.5111e-09, 0.0),
    2: (-1.6591, 0.0, 0.0, 0.0),
    4: (1.738, 0.00015432, 3.8186e-07, 0.0),
    19: (-22.6774, -0.00013542, 5.0739e-06, -6.228e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (65.6582, 1.8, 1.76802),  # 1
    (11.1606, 10.6, None),
    (-41.8065, 3.2, 1.76802),
    (17.5136, 3.8, None),
    (14.4408, 2.3, 1.92286),  # 5
    (23.094, 11.9986, None),
    (13.219, 1.5, 1.755),
    (37.929, 1.5974, None),
    (INF, 1.5, None),
    (21.6826, 6.5, 1.49782),  # 10
    (-9.3713, 1.0, 1.883),
    (-50.0183, 1.42, None),
    (11.9486, 1.2, 1.90366),
    (7.9899, 2.5, 1.49782),
    (-409.7597, 1.25, None),  # 15
    (-5817.7134, 1.8, 1.49782),
    (-17.31, 0.4, None),
    (-13.7854, 1.2, 1.76802),
    (-21.3255, 14.6664, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US8934176B2/example-4")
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
lens = build(ROWS, angle=49.415)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
