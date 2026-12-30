"""Wide-angle lens, 6 elements, 2.259 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.02682

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (192.95, 0.33932, -0.3681, 0.38565, -0.2986, 0.12239, -0.020529, 0.00045618),
    3: (-1.6382, 0.58504, -0.19857, -0.40011, 4.3226, -10.665, 12.699, -6.258),
    5: (-26.827, 0.11602, 0.048175, -2.1542, 11.879, -37.608, 60.592, -41.289),
    6: (-5.5896, 0.42945, -5.2371, 20.48, -48.544, 68.54, -53.101, 17.21),
    7: (-200.0, 0.38297, -3.7342, 12.389, -25.661, 32.163, -22.434, 6.7965),
    8: (-185.42, 0.15189, -0.98794, 2.1734, -3.097, 2.7776, -1.4142, 0.32864),
    9: (-9.2218, -0.20932, 0.4325, -0.52865, 0.43156, -0.22494, 0.068569, -0.0096308),
    10: (-24.092, -0.049673, -0.4077, 0.73018, -0.6668, 0.37169, -0.11336, 0.014),
    11: (2.2728, 0.41614, -0.67968, 0.73832, -0.6507, 0.33065, -0.085357, 0.0089298),
    12: (-2.6322, 0.18378, 0.55074, -1.0881, 0.82438, -0.32982, 0.068301, -0.0057294),
    13: (-3.7486, -0.27973, 0.18493, -0.28172, 0.2793, -0.1439, 0.036284, -0.0035364),
    14: (-3.033, -0.19358, 0.079758, -0.014727, -0.0028847, 0.001989, -0.00036453, 2.3402e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.852, None),  # 1
    (21.054, 0.292, 1.5444),
    (1.989, 0.56, None),
    (INF, -0.046, None),  # 4: stop
    (3.201, 0.938, 1.5444),  # 5
    (-1.067, 0.031, None),
    (-4.585, 0.21, 1.661),
    (3.743, 0.391, None),
    (2.477, 0.454, 1.5444),
    (2.317, 0.209, None),  # 10
    (4.627, 0.421, 1.5444),
    (-3.645, 0.209, None),
    (0.99, 0.439, 1.661),
    (0.714, 0.547, None),
    (INF, 0.21, 1.5168),  # 15
    (INF, 0.375, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11808922B2/embodiment-2")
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
lens = build(ROWS, angle=58.45)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
