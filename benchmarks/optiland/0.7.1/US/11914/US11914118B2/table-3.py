"""Zoom lens, 7 elements, 11.4 to 27.6 mm, f/3.1 to 5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.57  # no value depends on it

POSITIONS = {  # d7, d13, d17
    1: (8.855, 3.7915, 2.9389),
    2: (0.75, 2.5754, 12.26),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (0.0, -0.0001903, -3.512e-05, 1.259e-07, 4.304e-08, 6.802e-09, 0.0, 0.0, 0.0, 0.0),
    5: (-0.6616868, 0.0001232, -5.081e-05, -3.195e-06, 2.194e-07, 2.143e-08, 0.0, 0.0, 0.0, 0.0),
    6: (0.24905783, -0.0006981, -3.104e-05, 2.531e-06, 2.325e-07, -1.693e-08, 0.0, 0.0, 0.0, 0.0),
    7: (0.38059083, -0.0009117, -5.868e-06, 2.543e-06, 4.493e-07, -3.921e-08, -7.489e-10, 0.0, 0.0, 0.0),
    8: (-0.0703386, -0.0005374, -1.695e-05, -2.759e-06, 3.102e-08, -3.168e-09, 0.0, 0.0, 0.0, 0.0),
    9: (-72.936829, -0.0006811, 1.298e-05, 3.893e-08, -2.454e-07, 1.557e-08, 0.0, 0.0, 0.0, 0.0),
    10: (21.7557777, -0.0007081, -4.001e-05, 3.989e-06, 2.069e-06, -1.975e-07, 0.0, 0.0, 0.0, 0.0),
    11: (-4.7292087, 2.333e-05, -9.308e-05, 2.936e-06, 2.576e-06, -1.94e-07, 0.0, 0.0, 0.0, 0.0),
    12: (-6.2234119, 0.00129, 1.809e-05, -6.27e-06, -5.824e-07, 2.624e-07, 0.0, 0.0, 0.0, 0.0),
    13: (-92.999017, 0.002321, 9.815e-05, 9.063e-06, -5.634e-06, 7.127e-07, 1.184e-08, 0.0, 0.0, 0.0),
    14: (-23.45726, -0.0001681, 0.001416, -0.001777, 0.001567, -0.0008757, 0.0003049, -6.421e-05, 7.48e-06, -3.693e-07),
    15: (-13.039021, -0.004631, 0.005074, -0.006546, 0.00519, -0.002533, 0.0007665, -0.0001398, 1.403e-05, -5.935e-07),
    16: (-73.31389, -0.02718, 0.01634, -0.01685, 0.01266, -0.006135, 0.001882, -0.0003512, 3.627e-05, -1.586e-06),
    17: (-9.2589979, -0.01172, 0.004363, -0.003842, 0.00263, -0.001125, 0.0003002, -4.844e-05, 4.314e-06, -1.625e-07),
}  # fmt: skip


def rows(d7, d13, d17):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (INF, 2.5, 1.717),  # 1
        (INF, 2.5, 1.717),
        (INF, 1.8, None),
        (-37.7569, 0.7, 1.544),
        (9.3967, 0.058, None),  # 5
        (8.844, 0.95, 1.651),
        (13.0325, d7, None),
        (5.4635, 1.85, 1.497),
        (-25.4456, 1.3504, None),
        (88.6058, 1.2376, 1.544),  # 10
        (-7.8311, 0.0977, None),
        (-7.9656, 1.35, 1.635),
        (-56.4491, d13, None),
        (-9.1411, 2.05, 1.651),
        (-5.9525, 0.4597, None),  # 15
        (-8.4819, 1.1572, 1.544),
        (11.7052, d17, None),
        (INF, 0.11, 1.516),
        (INF, 0.5944, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11914118B2/table-3")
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
print(json.dumps(out))
