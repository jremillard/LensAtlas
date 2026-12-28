"""US10802249B2/embodiment-2: zoom lens, 12 elements, 24.72 to 82.99 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d2, d8, d13, d15, d18, d20, d24
    1: (24.72, 4.12, 41.19, 0.7, 29.39, 2.43, 4.5, 1.9, 11.24, 13.5),
    2: (44.55, 4.12, 25.9, 18.27, 11.54, 4.17, 2.76, 2.96, 10.17, 27.08),
    3: (82.99, 4.12, 14.61, 38.44, 2.19, 5.83, 1.1, 1.19, 11.95, 51.57),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 8.706e-07, -3.30664e-09, 8.10284e-12, -8.21623e-15),
    10: (0.0, -1.32652e-05, -3.3089e-08, 7.98028e-11, -1.14761e-12),
    11: (0.0, 2.53653e-05, -6.23597e-08, 1.5623e-10, -4.8082e-13),
    15: (0.0, 2.12233e-05, 4.34439e-08, -9.56978e-11, -1.80826e-13),
    22: (0.0, -5.39899e-06, 4.73439e-10, -2.94271e-11, -3.65857e-14),
}  # fmt: skip


def rows(d2, d8, d13, d15, d18, d20, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (73.104, 5.56, (1.59282, 68.6)),  # 1
        (458.385, d2, None),
        (80.59, 1.4, (1.85135, 40.1)),
        (17.527, 10.01, None),
        (-69.205, 1.0, (1.53775, 74.7)),  # 5
        (55.753, 0.55, None),
        (37.21, 4.09, (1.84666, 23.8)),
        (176.387, d8, None),
        (INF, 0.3, None),  # 9: stop
        (17.464, 7.51, (1.59201, 67)),  # 10
        (-40.412, 2.12, None),
        (-108.38, 0.8, (1.58267, 46.4)),
        (15.625, d13, None),
        (24.623, 4.89, (1.4971, 81.6)),
        (-33.199, d15, None),  # 15
        (-52.774, 4.22, (1.72916, 54.7)),
        (-14.579, 1.0, (2.00069, 25.5)),
        (-23.425, d18, None),
        (55.556, 0.8, (1.90043, 37.4)),
        (20.873, d20, None),  # 20
        (-25.21, 1.6, (1.62263, 58.2)),
        (-87.548, 0.15, None),
        (356.691, 4.32, (1.92286, 20.9)),
        (-58.359, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10802249B2/embodiment-2")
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
