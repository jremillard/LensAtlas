"""Zoom lens, 18 elements, 18.576 to 291.016 mm, f/3.58 to 6.36. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15

POSITIONS = {  # entrance pupil diameter, d5, d14, d24, d31
    1: (5.18201, 2.1208, 23.6913, 10.0165, 38.023282),
    2: (21.389, 50.6723, 7.8073, 3.1101, 85.338267),
    3: (45.776, 62.6701, 1.8, 2.9, 92.608069),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 8.236e-06, 2.6807e-08, -2.8568e-10, 8.9611e-13),
    21: (0.0, 8.3968e-06, 4.9005e-09, 0.0, 0.0),
    25: (0.0, -1.0594e-05, 2.6037e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d14, d24, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (107.0206, 1.8, 1.903658),  # 1
        (61.2968, 9.0132, 1.4565),
        (-505.7797, 0.1, None),
        (56.5708, 6.566, 1.603001),
        (263.1448, d5, None),  # 5
        (107.6633, 0.15, 1.55389),
        (79.4357, 1.2, 1.816),
        (12.5498, 5.8961, None),
        (-28.1361, 1.0, 1.816),
        (76.8103, 0.1, None),  # 10
        (29.033, 5.0805, 1.84666),
        (-28.2941, 0.7021, None),
        (-20.3234, 1.0, 1.788001),
        (328.3222, d14, None),
        (INF, 0.5, None),  # 15
        (38.5144, 4.3804, 1.52751),
        (-31.0868, 0.1, None),
        (24.8278, 5.7092, 1.497),
        (-22.4849, 1.0, 1.85026),
        (-1199.4167, 3.0, None),  # 20
        (-52.5575, 0.1, 1.55389),
        (-56.7769, 1.0, 1.772499),
        (32.9354, 1.9482, 1.805181),
        (83.4259, d24, None),
        (38.1701, 5.1517, 1.6779),  # 25
        (-30.3075, 0.1, None),
        (119.1216, 5.7937, 1.51179),
        (-16.9262, 1.0, 1.87878),
        (40.2625, 0.7994, None),
        (88.7687, 4.0188, 1.49797),  # 30
        (-31.8725, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9523843B2/example-2")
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
lens = build(table, epd=epd, angle=38.753)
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
