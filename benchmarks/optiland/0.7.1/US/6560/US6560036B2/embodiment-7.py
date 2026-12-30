"""Zoom viewfinder, angular magnification 0.56 to 1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (1.0, 11.1968, 4.3499),
    2: (6.4721, 5.5961, 4.4785),
    3: (10.807, 3.8554, 1.8843),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.0025, 1.6129e-05, -1.6562e-08, -5.2942e-10, 2.4014e-12),
    2: (-7.5644, 7.9439e-05, -6.4247e-07, 3.1685e-09, -6.4309e-12),
    3: (-0.0034, 0.00024666, -5.6037e-06, 6.6385e-08, -2.8442e-10),
    4: (-7.1076, 0.0025295, -6.8773e-05, 9.542e-07, -4.3823e-09),
    5: (-0.1215, 0.00051814, -0.00011126, 1.2404e-05, -2.0551e-07),
    7: (-3.8513, -0.0019076, 2.4277e-05, -4.9073e-06, 1.3939e-07),
    8: (-1.1916, -0.00067233, -2.0707e-05, 2.8726e-07, -2.4127e-08),
    9: (-0.001, 0.00018337, -5.8677e-06, 8.9164e-08, -5.5392e-10),
    12: (0.0, 0.0014506, -5.4943e-05, 0.0, 0.0),
    14: (0.0, -0.00017615, 2.6922e-06, 0.0, 0.0),
    15: (0.0, -0.0001261, 2.3118e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (17.5153, 7.2532, 1.49241),  # 1
        (-42.8141, d2, None),
        (-27.0058, 1.0, 1.58423),
        (6.5587, d4, None),
        (-6.0311, 1.0, 1.58423),  # 5
        (-12.2696, d6, None),
        (-9.8837, 3.8942, 1.49241),
        (-5.6473, 0.5, None),
        (12.3615, 30.3941, 1.52542),
        (-88.4033, 1.7969, None),  # 10
        (INF, 1.8361, None),
        (-71.3837, 17.5214, 1.52542),
        (-15.1669, 1.4283, None),
        (29.5261, 3.3776, 1.52542),
        (-27.4313, 15.765, None),  # 15
        (INF, 0.0, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6560036B2/embodiment-7")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
out["fe"] = focal_length(build(table[10:15], first=11))
out["f1"] = focal_length(build(table[0:2], first=1))
out["f2"] = focal_length(build(table[2:4], first=3))
out["gamma_1"] = None  # this program cannot calculate it
out["gamma_3"] = None  # this program cannot calculate it
print(json.dumps(out))
