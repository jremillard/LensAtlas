"""Wide-angle lens, 6 elements, 2.347 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.15049

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-30.351, 0.073023, -0.028093, 0.0098547, -0.0025012, 0.00041661, -3.8995e-05, 6.978e-07, 1.9363e-07, -1.192e-08),
    3: (0.0, 0.19127, -0.13771, 0.20628, -0.27213, 0.2665, -0.17238, 0.069535, -0.015761, 0.0015112),
    4: (-0.79791, 0.047188, -0.034172, 0.024496, 0.77836, -3.9677, 9.0851, -11.26, 7.2794, -1.9455),
    5: (-61.047, 0.015409, -0.23736, 2.243, -13.382, 49.474, -115.59, 165.08, -131.42, 44.592),
    7: (0.0, -0.049108, 0.10576, -1.529, 7.5059, -23.684, 45.965, -53.096, 31.481, -6.5593),
    8: (-0.15878, -0.098232, -0.76435, 5.3422, -22.674, 59.819, -99.99, 102.46, -58.882, 14.564),
    9: (0.0, -0.31889, 0.23329, -1.6578, 6.69, -16.353, 24.866, -22.882, 11.507, -2.3982),
    10: (-98.55, -0.03384, -0.20006, 0.39649, -0.48058, 0.43824, -0.28694, 0.12275, -0.030029, 0.0031507),
    11: (-14.522, -0.028291, 0.066033, -0.070711, 0.049097, -0.022178, 0.0068538, -0.001472, 0.00019434, -1.1245e-05),
    12: (-3.5855, -0.14759, 0.10129, -0.053109, 0.016972, 0.0050684, -0.0057361, 0.0017537, -0.00024029, 1.2772e-05),
    13: (-0.035782, -0.1126, 0.036471, -0.0097231, 0.0022072, -0.00036885, 4.1379e-05, -2.928e-06, 1.1801e-07, -2.0656e-09),
    14: (-5.1098, -0.051158, 0.016437, -0.0043666, 0.00082516, -0.00010564, 8.8705e-06, -4.6537e-07, 1.3917e-08, -1.8427e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -2.157, None),  # 1
    (-3.719, 0.587, 1.5444),
    (69.794, 1.044, None),
    (1.918, 0.495, 1.5444),
    (50.283, 0.031, None),  # 5
    (INF, 0.259, None),  # 6: stop
    (-33.707, 0.468, 1.5267),
    (-4.687, 0.157, None),
    (10.558, 0.268, 1.67),
    (4.28, 0.213, None),  # 10
    (-7.604, 1.142, 1.5444),
    (-0.773, 0.05, None),
    (3.851, 0.525, 1.6153),
    (0.781, 0.738, None),
    (INF, 0.21, 1.5168),  # 15
    (INF, 0.353, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11803039B2/table-17")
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


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=60.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
