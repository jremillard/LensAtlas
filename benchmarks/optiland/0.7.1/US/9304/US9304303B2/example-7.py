"""Zoom lens, 14 elements, 4.11 to 155.74 mm, f/3.09 to 6.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.21  # no value depends on it

POSITIONS = {  # d5, d12, d19, d22, d26
    1: (0.6, 28.378, 5.941, 3.744, 2.518139),
    2: (24.784, 9.267, 9.366, 18.93, 2.543407),
    3: (43.639, 0.659, 14.168, 31.379, 2.625187),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    11: (0.0, 0.0002111713, -1.2138508e-05, 1.0470648e-07, 2.8570893e-10, 0.0, 0.0),
    12: (0.0, 0.00016829279, -1.085718e-05, 1.4238292e-07, -6.3875237e-10, 0.0, 0.0),
    14: (0.0192, -5.189877e-05, 1.0802812e-06, -1.1611541e-07, 7.2486478e-09, -2.0244033e-10, 1.8879901e-12),
    18: (0.0, -0.00016727629, -1.5124851e-05, -3.9430676e-07, -8.3296333e-10, 0.0, 0.0),
    19: (0.0, 0.000113433, -1.0863046e-05, -4.4368767e-07, 8.9945171e-09, 0.0, 0.0),
    23: (0.0, -0.0017269178, 0.00013678435, -8.0552161e-06, 1.5082436e-07, 0.0, 0.0),
    24: (0.0, -0.0021618556, 0.00018380507, -1.0148114e-05, 1.868104e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d19, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (85.256, 1.2, 1.90366),  # 1
        (37.691, 5.306, 1.497),
        (-242.539, 0.1, None),
        (35.114, 4.012, 1.62229),
        (190.221, d5, None),  # 5
        (92.871, 0.6, 1.90366),
        (8.873, 4.65, None),
        (-12.152, 0.5, 1.83481),
        (14.3, 1.903, 1.94595),
        (-32.698, 0.8, None),  # 10
        (-24.217, 0.8, 1.58913),
        (-63.539, d12, None),
        (INF, 1.0, None),
        (9.219, 3.483, 1.7433),
        (-18.083, 3.46, 1.834),  # 15
        (6.636, 2.601, 1.618),
        (158.809, 0.715, None),
        (26.255, 1.283, 1.53048),
        (71.828, d19, None),
        (14.369, 2.455, 1.57098),  # 20
        (-40.101, 1.0, 1.90366),
        (52.671, d22, None),
        (36.052, 1.8, 1.53048),
        (599.956, 0.8, None),
        (INF, 0.6, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9304303B2/example-7")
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
