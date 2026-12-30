"""Wide-angle zoom lens for reflex cameras, 18.6-53.3 mm, f/3.4-5.8, embodiment 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.93  # no value depends on it

POSITIONS = {  # d9, d12, d17, d20, d25
    1: (31.71, 18.69, 1.79, 15.4, 37.0),
    2: (19.36, 14.75, 4.12, 13.06, 43.38),
    3: (8.66, 7.38, 8.38, 8.81, 55.01),
    4: (1.4, 3.1, 14.68, 2.3, 73.04667),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-1.0, 2.9563e-06, -1.7807e-08, 1.3876e-11),
    6: (-1.0, -2.3265e-06, -2.8621e-08, 1.1896e-10),
    7: (-1.0, -8.6218e-06, -1.7031e-08, 1.0722e-10),
    21: (-1.0, -1.8068e-05, -1.1262e-08, 6.7757e-11),
}  # fmt: skip


def rows(d9, d12, d17, d20, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (240.793, 1.6, 1.6968),  # 1
        (23.713, 0.2, 1.527),
        (18.002, 9.06, None),
        (102.026, 1.6, 1.6968),
        (30.476, 0.1, None),  # 5
        (20.304, 2.2, 1.52538),
        (20.376, 5.86, None),
        (55.499, 3.62, 1.84666),
        (146.313, d9, None),
        (44.245, 4.24, 1.60342),  # 10
        (-39.732, 1.6, 1.8061),
        (7212.805, d12, None),
        (90.075, 3.19, 1.51742),
        (-39.962, 0.1, None),
        (31.139, 4.46, 1.51742),  # 15
        (-36.601, 1.3, 1.84666),
        (222.957, d17, None),
        (-375.317, 2.99, 1.69895),
        (-23.206, 1.3, 1.79952),
        (89.088, d20, None),  # 20
        (119.292, 4.48, 1.52538),
        (-25.697, 0.1, None),
        (-5632.116, 1.5, 1.834),
        (24.364, 5.32, 1.51742),
        (-265.456, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6885506B2/embodiment-3")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
