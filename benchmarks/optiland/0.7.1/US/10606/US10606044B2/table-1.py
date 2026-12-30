"""Zoom lens, 20 elements, 28.858 to 72.7337 mm, f/2.9232 to 2.923. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d32
    1: (3.4612, 12.8313, 6.6361, 35.7783),
    2: (15.4239, 6.2213, 2.6888, 45.4571),
    3: (32.074, 0.5029, 0.5, 57.6298),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.14541e-05, -5.91316e-09, 4.63776e-11, -1.69037e-13, 5.02394e-16),
    14: (0.0, -4.10185e-06, -1.71684e-08, 3.67008e-11, -1.96302e-13, 0.0),
    30: (0.0, -1.94448e-05, -1.78252e-08, -3.07457e-12, -2.25995e-13, 0.0),
}  # fmt: skip


def rows(d5, d14, d21, d32):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (206.2595, 0.8, 1.92286),  # 1
        (105.4764, 4.6224, 1.618),
        (552.1674, 0.2, None),
        (52.6136, 5.7381, 1.6968),
        (123.9069, d5, None),  # 5
        (115.8365, 0.3, 1.5146),
        (72.7788, 1.0, 1.72916),
        (16.8434, 6.5483, None),
        (-45.9097, 0.8, 1.60562),
        (21.6571, 5.5636, 1.76182),  # 10
        (-92.3621, 5.8395, None),
        (-17.862, 0.8, 1.6968),
        (-28.0227, 0.2, 1.5146),
        (-28.0227, d14, None),
        (INF, 1.0, None),  # 15
        (53.2381, 0.8, 1.92286),
        (35.2262, 10.7982, 1.497),
        (-19.6892, 0.8, 1.8042),
        (-50.6521, 0.6915, None),
        (198.3532, 2.6654, 1.92286),  # 20
        (-165.9439, d21, None),
        (40.1555, 8.404, 1.59349),
        (-55.9229, 0.2, None),
        (-112.4693, 5.1793, 1.497),
        (-31.9203, 0.8, 1.90366),  # 25
        (-62.3177, 0.2, None),
        (30.8262, 2.1737, 1.8042),
        (16.5692, 5.8698, 1.497),
        (35.1367, 5.0995, None),
        (-216.6732, 0.2, 1.5146),  # 30
        (-99.7187, 1.0, 1.48749),
        (-2145.4491, d32, None),
        (INF, 2.0, 1.5168),
        (INF, 1.0, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10606044B2/table-1")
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
