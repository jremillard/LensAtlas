"""Wide-angle lens, 6 elements, 3.464 mm, f/1.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.9908

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-32.079, 0.095206, -0.032156, 0.018834, -0.0072032, 0.00095447, 0.00054723, -0.00025407, 3.2453e-05, -6.7245e-07),
    3: (-79.579, 0.12956, -0.062448, 0.10776, -0.15792, 0.17707, -0.13327, 0.063782, -0.01733, 0.002035),
    5: (-1.4459, 0.038152, -0.014701, 0.02599, 0.057083, -0.32796, 0.62865, -0.61704, 0.31208, -0.064438),
    6: (99.0, -0.013164, 0.0030408, -0.037601, 0.12748, -0.25616, 0.32937, -0.26405, 0.12096, -0.023779),
    7: (75.419, -0.024112, 0.019872, -0.33039, 0.95295, -1.4936, 1.2914, -0.5662, 0.068939, 0.016684),
    8: (3.1781, -0.012923, -0.10027, -0.52127, 1.7213, -2.2759, 1.5727, -0.55576, 0.07175, 0.0037222),
    9: (31.855, -0.11266, 0.10938, -1.1319, 2.5931, -2.9177, 1.7897, -0.5677, 0.07266, 0.0),
    10: (-28.273, -0.13205, 0.31879, -0.76168, 1.0219, -0.84886, 0.45182, -0.14856, 0.02719, -0.0020922),
    11: (-21.983, -0.10739, 0.23689, -0.33166, 0.20695, -0.029874, -0.026509, 0.014352, -0.0028043, 0.00020147),
    12: (-4.1867, -0.14985, 0.15898, -0.15483, 0.11015, -0.054341, 0.018107, -0.0037567, 0.00042885, -2.0415e-05),
    13: (-92.543, -0.054612, 0.01916, -0.018087, 0.011816, -0.0043793, 0.00095876, -0.00012262, 8.4656e-06, -2.4399e-07),
    14: (-4.6332, -0.032794, 0.0081891, -0.0021642, 0.00054584, -0.00010891, 1.4482e-05, -1.1801e-06, 5.3288e-08, -1.0216e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -1.073, None),  # 1
    (-5.661, 0.23, 1.5444),
    (-8.199, 0.843, None),
    (INF, -0.183, None),  # 4: stop
    (2.446, 0.478, 1.5444),  # 5
    (32.411, 0.464, None),
    (-12.42, 0.517, 1.5444),
    (-3.242, 0.063, None),
    (-10.381, 0.399, 1.661),
    (5.943, 0.133, None),  # 10
    (-14.969, 1.671, 1.5444),
    (-0.749, 0.033, None),
    (9.294, 0.526, 1.5385),
    (0.666, 0.76, None),
    (INF, 0.21, 1.5168),  # 15
    (INF, 0.454, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11782236B2/embodiment-2")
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
lens = build(ROWS, angle=48.3)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
