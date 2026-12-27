"""US8004772B2/table-14: zoom lens, 8 elements, 5.542 to 26.502 mm, f/2.89 to 6.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d19
    1: (5.5419, 2.88513, 43.7864, 16.7018, 2.9482, 4.6153, 0.508387),
    2: (12.5134, 4.73316, None, 5.2335, 11.5357, 3.9206, 0.464364),
    3: (26.5024, 6.09875, None, 0.2434, 26.7513, 3.0982, 0.505788),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -2.86219e-06, 5.09247e-07, -5.94077e-09, 1.6457e-12, 0.0, 0.0),
    2: (-1.53666, 5.02282e-04, 4.46163e-06, -9.10715e-07, 4.91821e-08, -1.09034e-09, 8.46522e-12),
    3: (0.0, 5.74073e-05, 3.98544e-06, -6.026e-07, 2.93515e-08, -6.16876e-10, 4.72214e-12),
    5: (0.0, -3.87012e-04, 1.94856e-06, -3.17953e-06, 4.47726e-07, -3.24123e-08, 9.30481e-10),
    14: (0.0, 2.21186e-04, -1.82685e-05, 5.87291e-07, 7.67561e-09, -4.19983e-10, 0.0),
    15: (0.0, 3.95412e-04, -2.36935e-05, 8.28888e-07, 3.84189e-09, -4.16995e-10, 0.0),
}  # fmt: skip


def rows(d4, d13, d15, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (177.478, 1.039, (1.85976, 40.6)),  # 1
        (6.636, 2.057, None),
        (11.131, 2.324, (1.99537, 20.7)),
        (21.129, d4, None),
        (6.034, 1.851, (1.80434, 40.8)),  # 5
        (143.527, 0.201, None),
        (15.895, 1.28, (1.72916, 54.7)),
        (-20.091, 0.012, (1.56732, 42.8)),
        (-20.091, 0.479, (1.76182, 26.6)),
        (4.562, 0.746, None),  # 10
        (24.993, 1.113, (1.6968, 55.5)),
        (-26.97, 0.487, None),
        (INF, d13, None),  # 13: stop
        (-141.285, 1.538, (1.68863, 52.8)),
        (-14.748, d15, None),  # 15
        (INF, 0.341, (1.5168, 64.2)),
        (INF, 0.609, None),
        (INF, 0.609, (1.5168, 64.2)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004772B2/table-14")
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
