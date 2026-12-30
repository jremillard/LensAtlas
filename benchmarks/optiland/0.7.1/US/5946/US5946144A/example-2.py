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
EPD = 0.049  # no value depends on it

POSITIONS = {  # object distance, d6, d18, d22
    1: (10.1907, 0.6884, 2.4801, -0.00791552),
    2: (13.0248, 0.7237, 2.4514, -0.0007071563),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.08075, -0.03247, 0.007817, -0.0005302),
    2: (0.0, 0.07457, 0.004371, -0.04559, 0.01934),
    5: (0.0, -0.0293, 0.01376, -0.02674, 0.05474),
    6: (0.0, -0.01074, -0.003023, 0.0139, 0.01245),
    8: (0.0, 0.05086, -0.255, -0.06525, -0.0161),
    9: (0.0, 0.4257, 0.2074, -0.03469, -0.04368),
    20: (-7.3445, -0.03866, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (5.0077, 0.242, 1.4902),  # 1
        (1.3495, 1.1381, None),
        (15.505, 0.1311, 1.5163),
        (1.6147, 1.2971, None),
        (2.6615, 0.1916, 1.5836),  # 5
        (28.4349, d6, None),
        (INF, 0.1477, None),
        (-1.232, 0.0877, 1.491),
        (-1.5055, 0.0599, None),
        (-1.6445, 0.0706, 1.6227),  # 10
        (-36.3769, 0.004, None),
        (69.6913, 0.2876, 1.6477),
        (-0.9981, 0.0041, None),
        (181.1857, 0.3608, 1.49),
        (-1.0563, 0.004, None),  # 15
        (-1.2864, 0.1008, 1.8467),
        (4.8851, 0.3866, 1.5808),
        (-1.418, d18, None),
        (INF, 0.0403, 1.4902),
        (-1.7569, 0.2016, None),  # 20
        (INF, 0.0605, 1.5163),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5946144A/example-2")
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
