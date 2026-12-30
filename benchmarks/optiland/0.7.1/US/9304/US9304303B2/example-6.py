"""Zoom lens, 13 elements, 4.12 to 140.45 mm, f/3.2 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.21  # no value depends on it

POSITIONS = {  # d5, d10, d17, d20, d24
    1: (0.874, 38.344, 6.423, 4.955, 2.488901),
    2: (24.165, 11.729, 7.89, 20.962, 2.518766),
    3: (43.777, 1.885, 15.394, 25.541, 2.463071),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -2.8722625e-05, 7.0295837e-08, -6.8877967e-09, 1.1192367e-10),
    12: (0.0192, -4.4021749e-05, 1.6475507e-07, -1.3614245e-08, 2.5768729e-10),
    16: (0.0, -3.4297128e-06, -6.7008329e-06, 8.5895252e-08, -3.6761721e-09),
    17: (0.0, 0.00020347612, -3.2120885e-06, 3.5029997e-08, 0.0),
    21: (0.0, -0.0030346265, 0.00028884789, -1.781672e-05, 3.7760197e-07),
    22: (0.0, -0.0042305201, 0.00039623056, -2.1495071e-05, 4.1555649e-07),
}  # fmt: skip


def rows(d5, d10, d17, d20, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (76.426, 1.4, 1.91082),  # 1
        (36.066, 5.098, 1.497),
        (-401.64, 0.1, None),
        (34.378, 4.022, 1.618),
        (182.645, d5, None),  # 5
        (-1503.646, 0.6, 1.91082),
        (8.648, 5.251, None),
        (-17.493, 0.758, 1.883),
        (15.22, 2.695, 2.00272),
        (-54.429, d10, None),  # 10
        (INF, 1.15, None),
        (9.913, 3.106, 1.7433),
        (-24.512, 4.828, 1.834),
        (6.745, 2.51, 1.618),
        (60.554, 0.978, None),  # 15
        (151.766, 1.2, 1.53048),
        (-61.989, d17, None),
        (13.14, 2.442, 1.57098),
        (-44.897, 0.6, 1.90366),
        (45.408, d20, None),  # 20
        (305.301, 1.79, 1.53048),
        (-83.66, 0.6, None),
        (INF, 0.6, 1.5168),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9304303B2/example-6")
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
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
