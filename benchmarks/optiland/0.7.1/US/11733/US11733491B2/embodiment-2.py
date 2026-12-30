"""Wide-angle lens, 6 elements, 2.629 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.09542

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-72.647, 0.0085806, -0.41441, 5.6689, -48.782, 261.25, -870.71, 1772.2, -2014.1, 981.06),
    3: (-73.723, -0.096931, 0.062722, 2.3153, -46.912, 480.66, -2712.5, 8835.9, -15493.0, 11444.0),
    5: (35.606, -0.21655, -0.34843, 3.6715, -29.453, 121.67, -111.99, -865.61, 3093.2, -3064.3),
    6: (0.10016, 0.31777, -5.0625, 35.58, -183.86, 668.09, -1634.3, 2543.4, -2268.6, 884.63),
    7: (-99.0, 0.27829, -3.9954, 23.641, -102.08, 307.97, -620.05, 787.66, -569.31, 178.21),
    8: (-50.059, 0.24202, -1.1242, 3.6248, -10.607, 23.858, -37.001, 36.488, -20.322, 4.8124),
    9: (-57.083, -0.23164, 0.016351, -0.2914, 1.9195, -5.356, 7.0256, -3.187, -0.75294, 0.70798),
    10: (-9.0571, -0.24614, 0.42613, -1.2379, 2.4672, -3.0197, 1.9903, -0.55469, -0.030575, 0.035467),
    11: (-8.2788, -0.15881, 0.48563, -0.2021, -2.5257, 7.9719, -11.404, 8.7847, -3.5341, 0.58343),
    12: (-3.8309, -0.5812, 1.6048, -4.0384, 7.4249, -9.4284, 7.8862, -4.0387, 1.1334, -0.13284),
    13: (-0.60385, -0.032286, -0.053946, 0.0021701, 0.037598, -0.030757, 0.012021, -0.0026107, 0.00030269, -1.4632e-05),
    14: (-5.5823, 0.05265, -0.10601, 0.072898, -0.02952, 0.0075304, -0.0012192, 0.00012092, -6.6589e-06, 1.5457e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.27, None),  # 1
    (4.996, 0.21, 1.6701),
    (5.72, 0.06, None),
    (INF, 0.022, None),  # 4: stop
    (8.381, 0.537, 1.5661),  # 5
    (-1.425, 0.03, None),
    (-16.983, 0.2, 1.6701),
    (2.502, 0.188, None),
    (3.155, 0.305, 1.5444),
    (2.672, 0.309, None),  # 10
    (-1.741, 0.775, 1.5346),
    (-0.616, 0.03, None),
    (2.012, 0.489, 1.6701),
    (0.693, 0.7, None),
    (INF, 0.21, 1.5168),  # 15
    (INF, 0.461, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11733491B2/embodiment-2")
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
lens = build(ROWS, angle=50.2)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
