"""Zoom lens, 11 elements, 1 to 2.61 mm, f/1.89 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8

POSITIONS = {  # entrance pupil diameter, d7, d8, d17, d19
    1: (0.529101, 3.2761, 0.6377, 0.2899, 0.9276),
    2: (0.678112, 1.6824, 0.2609, 0.6096, 1.2823),
    3: (0.90625, 0.2754, 0.2609, 1.1989, 1.736),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.9806, 0.0233722, 0.00381451, -6.76763e-05, 0.000448974),
    5: (0.0, 0.00724689, 0.000457198, 7.90953e-05, 0.0),
    9: (0.0, -0.00998395, 0.000395148, -9.50475e-06, 0.0),
    10: (0.0, 0.0249002, -0.00257958, 0.000560638, 0.0),
    16: (0.0, 0.00997605, 0.0111669, 0.0, 0.0),
    18: (0.0, -0.241407, 0.243184, -0.121077, 0.0),
    19: (0.0, -0.290349, 0.252226, -0.144635, -0.00238312),
}  # fmt: skip


def rows(d7, d8, d17, d19):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (6.6433, 0.2029, 1.6935),  # 1
        (1.3035, 1.2899, None),
        (-3.9937, 0.1304, 1.603),
        (4.3093, 0.2899, 1.7433),
        (12.5586, 0.029, None),  # 5
        (3.7196, 0.2899, 2.000694),
        (8.312, d7, None),
        (INF, d8, None),
        (1.9251, 0.5507, 1.7433),
        (-6.1015, 0.0378, None),  # 10
        (4.285, 0.3768, 1.497),
        (-5.571, 0.1014, 1.737999),
        (1.6533, 0.3601, None),
        (2.9944, 0.1014, 1.737999),
        (1.8979, 0.5072, 1.497103),  # 15
        (-2.2522, 0.0, None),
        (INF, d17, None),
        (2.7913, 0.1739, 1.6935),
        (1.3004, d19, None),
        (3.0321, 0.6812, 1.72916),  # 20
        (-16.5003, 0.2958, None),
        (INF, 0.0681, 1.5168),
        (INF, 0.1178, None),
        (INF, 0.1014, 1.5168),
        (INF, 0.1855, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US11002948B2/example-6")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
# From surface 21, the last one with power.
out["bf_1"] = focus(lens) + sum(thickness for _, thickness, _ in table[20:-1])
lens = build(table, epd=epd, angle=50.0)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 21, the last one with power.
out["bf_2"] = focus(lens) + sum(thickness for _, thickness, _ in table[20:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 21, the last one with power.
out["bf_3"] = focus(lens) + sum(thickness for _, thickness, _ in table[20:-1])
print(json.dumps(out))
