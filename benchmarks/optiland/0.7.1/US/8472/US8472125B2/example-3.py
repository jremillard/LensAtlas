"""Zoom lens, 5 elements, 3.366 to 9.222 mm, f/4.22 to 7.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5

POSITIONS = {  # entrance pupil diameter, d2, d7, d11
    1: (0.797441, 4.405, 0.504, 0.308),
    2: (1.09152, 1.723, 0.737, 2.74),
    3: (1.29887, 0.594, 1.202, 3.396),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00259195, -8.94631e-05, -3.24372e-06, 3.79659e-07),
    2: (0.0, 0.00297022, 0.000287666, 4.038e-05, -2.37724e-05),
    3: (0.0, -0.0001953, 0.00102292, -0.00024924, 0.000185337),
    4: (0.0, 0.0120109, 0.000833971, 0.000594627, 0.000218635),
    6: (0.0, -0.030192, -0.0218034, 0.00521537, -0.0178632),
    7: (0.0, -0.0379732, -0.00792555, -0.000394979, -0.00263545),
    8: (0.0, -0.0132718, 0.0187234, 0.00922477, -0.00403894),
    9: (0.0, -0.00163399, 0.0123796, -0.00220081, 5.96643e-05),
    10: (0.0, -0.0053758, 0.000430194, -1.21108e-05, 1.28388e-07),
    11: (0.0, -0.0028154, 3.47505e-05, 8.45659e-06, -4.49837e-07),
}  # fmt: skip


def rows(d2, d7, d11):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (12.6174, 0.7, 1.7545),  # 1
        (2.2996, d2, None),
        (2.1497, 1.2848, 1.64015),
        (21.027, 0.4424, None),
        (INF, 0.3952, None),  # 5
        (7.1112, 1.1498, 1.57859),
        (-2.776, d7, None),
        (-1.6781, 0.6, 1.99442),
        (-10.2655, 1.5132, None),
        (23.3814, 1.5224, 2.0017),  # 10
        (-11.3, d11, None),
        (INF, 0.3, 1.5168),
        (INF, 0.3, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8472125B2/example-3")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[10:-1])
lens = build(table, epd=epd, angle=48.423)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
