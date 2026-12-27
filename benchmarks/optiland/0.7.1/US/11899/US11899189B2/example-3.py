"""US11899189B2/example-3: zoom lens, 19 elements, 72 to 194 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d20, d25, d36
    1: (72.0, 2.9, 11.5, 1.5, 56.704, 13.716, 2.0, 53.827673),
    2: (135.0, 2.9, None, 37.556, 20.648, 11.844, 3.872, 53.828546),
    3: (194.0, 2.9, None, 56.704, 1.5, 13.716, 2.0, 53.829169),
}

ASPHERES = {  # surface: K, A4, A6
    15: (0.0, -1.2698e-06, -9.34669e-11),
}  # fmt: skip


def rows(d5, d13, d20, d25, d36):
    """Surfaces 1 to 36: radius, thickness, (index, Abbe number)."""
    return [
        (167.356, 2.8, (1.953747, 32.32)),  # 1
        (93.018, 7.924, (1.49782, 82.57)),
        (1434.067, 0.2, None),
        (104.275, 7.345, (1.59319, 67.9)),
        (-12156.219, d5, None),  # 5
        (60.998, 2.4, (1.762, 40.11)),
        (33.455, 6.781, None),
        (-170.774, 1.8, (1.49782, 82.57)),
        (81.934, 0.1, None),
        (47.36, 4.035, (1.846663, 23.78)),  # 10
        (111.622, 12.34, None),
        (-65.553, 1.8, (1.59319, 67.9)),
        (-1952.577, d13, None),
        (INF, 2.5, None),  # 14: stop
        (123.03, 3.035, (1.7725, 49.62)),  # 15
        (2330.078, 0.1, None),
        (51.25, 6.876, (1.49782, 82.57)),
        (-259.509, 3.112, None),
        (55.078, 2.4, (1.72825, 28.38)),
        (36.743, d20, None),  # 20
        (67.767, 6.37, (1.49782, 82.57)),
        (-51.825, 1.8, (1.64769, 33.72)),
        (-532.68, 0.1, None),
        (79.662, 3.972, (1.618, 63.34)),
        (-166.555, d25, None),  # 25
        (49.657, 1.8, (1.90366, 31.27)),
        (30.96, 5.571, None),
        (160.283, 4.0, (1.846663, 23.78)),
        (-52.297, 1.5, (1.744, 44.8)),
        (35.836, 6.845, None),  # 30
        (-74.563, 1.5, (1.60342, 38.03)),
        (108.157, 4.512, None),
        (-15102.398, 3.13, (1.816, 46.59)),
        (-89.747, 0.2, None),
        (50.592, 4.745, (1.59319, 67.9)),  # 35
        (1672.813, d36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11899189B2/example-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
