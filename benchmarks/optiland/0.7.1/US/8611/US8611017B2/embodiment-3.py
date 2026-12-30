"""Zoom lens, 7 elements, 4.7 to 13.4 mm, f/3.77 to 5.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6

POSITIONS = {  # entrance pupil diameter, d3, d10, d12, d14
    1: (1.24644, 6.30989, 1.52559, 1.50804, 0.36024),
    2: (1.93038, 3.55502, 4.44885, 0.77439, 0.92574),
    3: (2.58984, 0.4032, 4.74336, 0.32148, 4.23602),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (8.8053, 0.0019481, -8.6255e-05, 5.9958e-06, 0.0),
    2: (0.0077, -0.00017118, 0.00012258, 0.0, 0.0),
    3: (2.2663, 0.00087413, -8.3672e-05, 8.618e-06, 0.0),
    4: (0.5702, 0.00039549, -6.7297e-05, 0.00012869, -6.305e-06),
    7: (-0.1587, -0.014584, -0.0048736, 0.0011968, -0.00053555),
    8: (101500.0, -0.0071816, -0.00061465, 0.0, 0.0),
    10: (-0.3103, 0.0033139, -0.0033326, 0.0012384, 0.0),
    11: (-1934000000.0, -0.0055394, -0.0012191, 0.00012173, 0.0),
    12: (-4.7468, -0.01352, 0.00070373, 0.0, 0.0),
    13: (-9.7335, -0.0072321, 0.0020854, -0.00011702, 0.0),
    14: (-854400000.0, 0.0024465, -0.00017766, -2.2458e-06, 0.0),
}  # fmt: skip


def rows(d3, d10, d12, d14):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-13.0201, 0.5005, 1.58313),  # 1
        (9.5566, 0.2606, 1.63387),
        (14.1833, d3, None),
        (3.0008, 0.8458, 1.54454),
        (-19640.0, 0.2, None),  # 5
        (INF, 0.1518, None),
        (4.4399, 0.7801, 1.54454),
        (-378.8363, 0.1675, None),
        (-389.6943, 0.4786, 1.60687),
        (2.6295, d10, None),  # 10
        (-202800.0, 1.4167, 1.54454),
        (-2.9832, d12, None),
        (-3.686, 0.6942, 1.54454),
        (-8766.4733, d14, None),
        (INF, 0.4, 1.51633),  # 15
        (INF, 0.4, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8611017B2/embodiment-3")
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
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
lens = build(table, epd=epd, angle=34.63)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
print(json.dumps(out))
