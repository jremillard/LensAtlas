"""Zoom lens, 6 elements, 4.701 to 13.399 mm, f/3.38 to 5.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6

POSITIONS = {  # entrance pupil diameter, d3, d8, d10, d12
    1: (1.38991, 5.85008, 1.26083, 1.89171, 0.30013),
    2: (2.08956, 3.45351, 2.8908, 0.94414, 2.01345),
    3: (2.59265, 0.39989, 3.77807, 0.61473, 4.50995),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (2.0351, 0.003718, -0.00024145, 7.3163e-06, 0.0),
    2: (0.4494, 0.0095068, -0.0013013, 6.5587e-05, 0.0),
    3: (26.6308, 0.0035642, -0.0004596, 1.5817e-05, 0.0),
    4: (-0.1182, 0.0026554, 0.00063836, 2.2038e-06, 4.595e-05),
    5: (-1157000000.0, 0.010894, -0.0009981, 0.0, 0.0),
    7: (52.7438, -0.0028654, -0.0056948, 0.001574, -0.00066403),
    8: (0.3832, -0.0029564, -0.0028904, 0.00055043, 0.0),
    9: (-2421000000.0, -0.0078144, -0.0015147, 0.00010785, 0.0),
    10: (-3.3051, -0.010433, 0.00073724, 1.2763e-05, 0.0),
    11: (-0.0125, 0.017258, 0.00094367, 5.8476e-05, 0.0),
}  # fmt: skip


def rows(d3, d8, d10, d12):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-10.9672, 0.64, 1.54454),  # 1
        (12.4773, 0.3865, 1.63387),
        (18.4967, d3, None),
        (2.7778, 1.3154, 1.54454),
        (-23310.0, 0.2, None),  # 5
        (INF, 0.25, None),
        (16.3389, 0.9726, 1.6298),
        (4.7537, d8, None),
        (-212100.0, 1.6834, 1.54454),
        (-2.9018, d10, None),  # 10
        (-2.7194, 0.45, 1.53071),
        (-1111.9523, d12, None),
        (INF, 0.4, 1.51633),
        (INF, 0.3995, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8611017B2/embodiment-4")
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[11:-1])
lens = build(table, epd=epd, angle=34.72)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[11:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[11:-1])
print(json.dumps(out))
