"""Wide-angle lens, 6 elements, 1.782 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.7425

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (36.964, 0.99103, -1.9122, 3.4211, -4.1727, 2.8072, -1.0381, 0.21229),
    3: (4.0678, 1.304, -0.61657, -9.4901, 73.716, -221.24, 297.28, -160.43),
    5: (-5.3918, 0.15905, -3.0749, 51.636, -564.76, 3418.0, -11019.0, 14601.0),
    6: (-13.932, -1.2753, 4.6147, -22.976, 85.4, -217.85, 295.61, -162.36),
    7: (50.02, -0.43793, -1.6404, 9.481, -32.22, 63.321, -87.667, 65.949),
    8: (-15.05, 0.17062, -2.3072, 10.545, -27.969, 42.667, -34.919, 12.129),
    9: (8.779, 0.47828, -1.2094, 2.8986, -3.6252, 1.6573, 0.46479, -0.50615),
    10: (-4.3093, 0.73259, -4.2863, 9.592, -11.795, 8.7419, -3.655, 0.64796),
    11: (65.839, 0.92224, -3.2961, 4.4365, -2.4596, -0.085024, 0.58244, -0.15263),
    12: (-1.631, 1.3639, -3.9163, 5.7412, -4.8635, 2.3919, -0.6422, 0.073727),
    13: (-2.3101, 0.25668, -3.5858, 7.3698, -7.5842, 4.2306, -1.2113, 0.13951),
    14: (-1.721, -0.93948, 1.046, -0.714, 0.3033, -0.079226, 0.011522, -0.00069878),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.778, None),  # 1
    (-6.271, 0.226, 1.5444),
    (2.418, 0.552, None),
    (INF, -0.031, None),  # 4: stop
    (2.194, 0.644, 1.5444),  # 5
    (-1.09, 0.12, None),
    (5.279, 0.213, 1.64),
    (1.607, 0.199, None),
    (-3.58, 0.614, 1.5444),
    (-1.298, 0.032, None),  # 10
    (-11.064, 0.502, 1.5444),
    (-1.258, 0.035, None),
    (1.777, 0.323, 1.64),
    (0.64, 0.543, None),
    (INF, 0.21, 1.5168),  # 15
    (INF, 0.214, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11966016B2/embodiment-1")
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
