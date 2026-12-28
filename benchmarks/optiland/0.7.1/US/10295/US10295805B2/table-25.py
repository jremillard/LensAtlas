"""US10295805B2/table-25: zoom lens, 16 elements, 11.25 to 17.7 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d10, d17, d21, d28
    1: (11.25, 2.9, 52.7, 13.885, 1.666, 10.394, 37.722311),
    2: (14.0, 2.9, 45.3, 8.026, 8.374, 6.033, 41.091244),
    3: (17.7, 2.9, 38.2, 2.822, 15.192, 1.483, 46.643701),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 3.874e-05, -1.158e-07, 3.322e-10, -5.358e-13, 3.883e-16),
    5: (-0.356, 7.396e-05, -4.141e-07, 2.135e-09, -6.792e-12, 0.0),
    27: (0.0, -7.407e-05, -3.939e-07, 2.197e-09, 8.97e-12, -2.774e-14),
    28: (0.0, -4.488e-05, -3.44e-07, 3.148e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d10, d17, d21, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (142.085, 2.8, (1.6935, 53.2)),  # 1
        (26.216, 6.167, None),
        (86.76, 1.7, (1.72916, 54.7)),
        (18.186, 0.2, (1.52972, 42.7)),
        (19.805, 8.746, None),  # 5
        (-40.482, 1.952, (1.81, 35.4)),
        (188.291, 1.5, None),
        (57.177, 8.426, (1.54154, 47)),
        (-15.395, 1.5, (1.82, 46.6)),
        (-35.964, d10, None),  # 10
        (68.53, 7.242, (1.5673, 42.8)),
        (-17.874, 1.3, (1.82, 46.3)),
        (-65.091, 0.2, None),
        (119.348, 2.106, (1.58733, 41.4)),
        (-198.635, 2.511, None),  # 15
        (297.62, 2.735, (1.497, 81.6)),
        (-43.21, d17, None),
        (INF, 2.508, None),  # 18: stop
        (-41.613, 1.3, (1.804, 46.6)),
        (24.884, 3.8, (1.84666, 23.8)),  # 20
        (-726.885, d21, None),
        (22.286, 5.547, (1.43875, 95)),
        (-38.164, 0.124, None),
        (-97.229, 1.3, (1.84666, 23.8)),
        (31.047, 5.493, (1.497, 81.6)),  # 25
        (-31.242, 0.15, None),
        (37034.214, 1.449, (1.51633, 64.1)),
        (-135.641, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10295805B2/table-25")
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
