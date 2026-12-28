"""US9798123B2/table-25: zoom lens, 16 elements, 16.4 to 78 mm, f/4 to 6.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d20, d23, d28
    1: (16.4, 4.0, 42.6, 1.79, 20.444, 1.8, 5.376, 24.054146),
    2: (33.53, 5.0, 22.7, 18.436, 9.086, 2.97, 2.65, 37.710759),
    3: (78.0, 6.1, 10.2, 43.555, 2.288, 3.364, 1.5, 52.230328),
}

ASPHERES = {  # surface: K, A4, A6, A8
    24: (0.0, -3.712e-05, -9.621e-08, 7.962e-10),
    25: (0.0, -3.986e-06, -1.063e-07, 7.354e-10),
}  # fmt: skip


def rows(d5, d13, d20, d23, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (195.88, 2.0, (1.84666, 23.8)),  # 1
        (66.236, 6.418, (1.618, 63.4)),
        (1731.861, 0.1, None),
        (60.993, 4.955, (1.834, 37.2)),
        (177.413, d5, None),  # 5
        (42.812, 1.7, (1.83481, 42.7)),
        (12.897, 6.016, None),
        (-41.434, 1.0, (1.816, 46.6)),
        (30.351, 1.681, None),
        (25.069, 5.106, (1.7552, 27.5)),  # 10
        (-27.403, 0.513, None),
        (-22.894, 1.523, (1.6516, 58.5)),
        (104.642, d13, None),
        (INF, 2.071, None),  # 14: stop
        (24.694, 1.545, (1.834, 37.2)),  # 15
        (14.183, 3.566, (1.6935, 53.2)),
        (-105.065, 0.1, None),
        (19.304, 3.267, (1.497, 81.6)),
        (-59.248, 0.9, (1.84666, 23.8)),
        (56.617, d20, None),  # 20
        (-114.022, 0.8, (1.72, 50.2)),
        (16.363, 2.847, (1.8, 29.9)),
        (57.572, d23, None),
        (51.996, 3.809, (1.55332, 71.7)),
        (-26.843, 5.454, None),  # 25
        (-45.515, 5.085, (1.497, 81.6)),
        (-12.268, 1.5, (1.83481, 42.7)),
        (-27.991, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9798123B2/table-25")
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
