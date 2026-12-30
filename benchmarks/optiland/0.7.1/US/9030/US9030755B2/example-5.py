"""Zoom lens, 22 elements, 18.543 to 291.206 mm, f/3.62 to 5.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16

POSITIONS = {  # entrance pupil diameter, d5, d15, d23, d29, d36, d38
    1: (5.12239, 2.157, 33.9625, 3.477, 10.5351, 1.0, 37.95254),
    2: (18.372, 53.0086, 11.4385, 11.5756, 2.4366, 5.0049, 66.293253),
    3: (49.4408, 76.4053, 2.0, 13.0122, 1.0, 10.1037, 72.767534),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.14e-06, 5.15e-10, -3.39e-11, 1.15e-13),
    24: (0.0, 5.16e-06, -1.44e-09, 0.0, 0.0),
    30: (0.0, -1.53e-05, 9.53e-10, 1.81e-11, -2.21e-13),
}  # fmt: skip


def rows(d5, d15, d23, d29, d36, d38):
    """Surfaces 1 to 38: radius, thickness, index."""
    return [
        (183.8128, 2.2, 1.834),  # 1
        (68.6903, 8.8, 1.49782),
        (-504.7384, 0.1, None),
        (73.0606, 6.45, 1.59319),
        (2000.3232, d5, None),  # 5
        (84.7687, 0.1, 1.55389),
        (73.9375, 1.2, 1.834807),
        (17.062, 6.95, None),
        (-37.9316, 1.0, 1.816),
        (77.2318, 0.15, None),  # 10
        (36.2967, 5.3, 1.784723),
        (-36.2967, 0.8, None),
        (-25.7096, 1.0, 1.816),
        (66.9546, 2.05, 1.80809),
        (-589.9831, d15, None),  # 15
        (INF, 1.0, None),
        (67.9222, 3.4, 1.59319),
        (-48.8556, 0.1, None),
        (69.8459, 2.45, 1.48749),
        (-136.5501, 0.1, None),  # 20
        (47.3651, 4.2, 1.48749),
        (-36.0896, 1.0, 1.80809),
        (-200.7347, d23, None),
        (-53.5356, 0.2, 1.55389),
        (-55.6452, 0.9, 1.696797),  # 25
        (28.7775, 2.15, 1.72825),
        (94.2002, 4.3184, None),
        (-27.4321, 1.0, 1.729157),
        (-77.9613, d29, None),
        (-362.459, 4.65, 1.58913),  # 30
        (-24.8717, 0.1, None),
        (31.1875, 5.85, 1.48749),
        (-43.3507, 1.45, None),
        (-109.5045, 1.0, 1.882997),
        (20.3576, 5.3, 1.548141),  # 35
        (-592.9568, d36, None),
        (-685.0361, 1.2, 1.48749),
        (-1867.9116, d38, None),  # 38
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9030755B2/example-5")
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
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=38.855)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
