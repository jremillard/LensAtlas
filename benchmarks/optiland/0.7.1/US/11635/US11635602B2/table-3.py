"""US11635602B2/table-3: zoom lens, 17 elements, 15.45 to 33.95 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d8, d15, d18, d21, d30
    1: (15.45, 4.12, 54.47, 31.66, 4.17, 1.33, 9.39, 19.25),
    2: (24.0, 4.12, 42.03, 13.68, 1.0, 9.2, 1.2, 31.83),
    3: (33.95, 4.12, 32.51, 1.99, 4.73, 1.54, 0.99, 46.78),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.14504e-05, -2.1273e-08, 2.48071e-11, -2.75711e-14, 3.55721e-17, -2.03057e-20),
    2: (-1.0, 5.21867e-06, 1.37128e-08, 4.31211e-11, 8.52116e-13, -1.13696e-14, 2.15479e-17),
    3: (0.0, -4.61176e-05, 3.18972e-07, -1.17323e-09, 2.01382e-12, -1.08423e-15, 0.0),
    4: (0.0, -3.47158e-05, 3.50862e-07, -1.52193e-09, 4.17102e-12, -3.99915e-15, 0.0),
    27: (0.0, -1.52167e-04, 5.57922e-07, -9.96814e-10, -6.24719e-13, 0.0, 0.0),
    28: (0.0, -1.19117e-04, 7.50662e-07, -1.90586e-09, 1.84128e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d15, d18, d21, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (8881.91, 2.7, (1.58313, 59.4)),  # 1
        (14.633, 10.0, None),
        (119.173, 2.0, (1.854, 40.4)),
        (55.322, 6.1, None),
        (-40.539, 1.6, (1.53775, 74.7)),  # 5
        (52.474, 0.5, None),
        (43.557, 6.4, (1.72047, 34.7)),
        (-74.847, d8, None),
        (45.567, 0.9, (2.0509, 26.9)),
        (34.603, 3.0, (1.57501, 41.5)),  # 10
        (-233.78, 5.95, None),
        (INF, 1.0, None),  # 12: stop
        (23.075, 1.0, (2.00069, 25.5)),
        (18.608, 5.3, (1.497, 81.5)),
        (-104.424, d15, None),  # 15
        (-92.808, 0.9, (1.90043, 37.4)),
        (58.221, 2.3, (1.64769, 33.8)),
        (-117.213, d18, None),
        (-57.54, 3.0, (1.84666, 23.8)),
        (-19.179, 0.9, (1.95375, 32.3)),  # 20
        (-402.0, d21, None),
        (23.177, 8.9, (1.497, 81.5)),
        (-55.505, 0.15, None),
        (34.946, 7.7, (1.497, 81.5)),
        (-31.01, 1.2, (1.883, 40.8)),  # 25
        (75.185, 3.1, None),
        (573.429, 1.8, (1.854, 40.4)),
        (38.442, 2.1, None),
        (96.682, 5.7, (1.59551, 39.2)),
        (-42.957, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11635602B2/table-3")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
