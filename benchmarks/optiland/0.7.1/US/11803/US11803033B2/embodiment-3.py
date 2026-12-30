"""Wide-angle lens, 5 elements, 2.1 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.933333

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-9.7293, 0.29887, -0.16588, -0.13831, 0.57081, -0.74087, 0.53151, -0.22409, 0.053163, -0.0057312),
    3: (-14.718, 0.54245, -1.8175, 12.986, -59.768, 166.13, -278.05, 273.8, -145.13, 31.711),
    5: (2.0671, 0.56599, -13.779, 185.23, -1521.1, 7856.7, -25609.0, 50934.0, -56272.0, 26449.0),
    6: (-7.0325, 0.019033, -5.7993, 50.865, -253.08, 786.6, -1556.3, 1904.1, -1316.2, 394.01),
    7: (-3.7578, 0.17544, -4.5434, 21.523, -60.209, 108.69, -130.58, 102.5, -48.323, 10.494),
    8: (5.7182, 0.5349, -4.1183, 13.598, -27.755, 37.131, -32.533, 17.877, -5.5539, 0.74039),
    9: (-4.7017, 0.48558, -1.3106, 1.4592, 0.17542, -1.9126, 1.9212, -0.95011, 0.25802, -0.032105),
    10: (-2.484, -0.38261, 1.468, -4.0506, 6.9109, -7.5145, 5.1798, -2.1623, 0.49458, -0.047346),
    11: (-14.533, -0.044619, -0.13724, 0.12421, -0.061887, 0.017949, -0.0030986, 0.00045359, -6.2921e-05, 3.8283e-06),
    12: (-4.0219, -0.12965, 0.079056, -0.051282, 0.02743, -0.010339, 0.0025284, -0.00037879, 3.139e-05, -1.0923e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.942, None),  # 1
    (-3.462, 0.32, 1.5444),
    (-9.13, 0.622, None),
    (INF, 0.001, None),  # 4: stop
    (5.588, 0.758, 1.5444),  # 5
    (-1.644, 0.152, None),
    (10.041, 0.23, 1.661),
    (5.473, 0.195, None),
    (-1.869, 1.08, 1.5444),
    (-0.925, 0.129, None),  # 10
    (1.262, 0.471, 1.67),
    (0.672, 0.5, None),
    (INF, 0.21, 1.5168),
    (INF, 0.442, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11803033B2/embodiment-3")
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
lens = build(ROWS, angle=59.9)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
