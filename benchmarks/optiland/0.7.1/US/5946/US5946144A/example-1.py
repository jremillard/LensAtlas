"""Wide-angle projection lens with a Fresnel lens, 12 and 15 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d6, d18, d22
    1: (10.2233, 0.6815, 2.2427, 0.005039973),
    2: (13.0731, 0.7155, 2.2196, 0.006942287),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.08017, -0.02765, 0.005868, -0.0003679),
    2: (0.0, 0.07947, 0.007336, -0.03549, 0.01378),
    5: (0.0, -0.03382, 0.005365, -0.02235, 0.04393),
    6: (0.0, -0.01089, 0.004016, 0.008496, -0.00778),
    8: (0.0, 0.03967, -0.2292, -0.05579, -0.01381),
    9: (0.0, 0.4012, 0.1848, -0.0303, -0.03589),
    20: (-7.3426, -0.037, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (5.9423, 0.248, 1.4902),  # 1
        (1.3713, 1.1393, None),
        (8.7572, 0.1344, 1.5163),
        (1.6803, 1.0386, None),
        (2.597, 0.1964, 1.5836),  # 5
        (21.2455, d6, None),
        (INF, 0.1563, None),
        (-1.2598, 0.0899, 1.491),
        (-1.5424, 0.0588, None),
        (-1.7888, 0.0724, 1.6338),  # 10
        (-20.8276, 0.0041, None),
        (-76.4228, 0.3035, 1.6411),
        (-1.0117, 0.0041, None),
        (-382.3946, 0.3824, 1.5368),
        (-1.1065, 0.0041, None),  # 15
        (-1.3386, 0.1038, 1.8467),
        (4.5533, 0.4066, 1.6285),
        (-1.5795, d18, None),
        (INF, 0.0413, 1.4902),
        (-1.7086, 0.2067, None),  # 20
        (INF, 0.062, 1.5163),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5946144A/example-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_1"] = magnification(lens)
out["fg1"] = focal_length(build(table[0:6], first=1))
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
