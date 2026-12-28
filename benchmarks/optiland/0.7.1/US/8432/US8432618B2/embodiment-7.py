"""US8432618B2/embodiment-7: zoom lens, 11 elements, 4.75 to 82.696 mm, f/2.91 to 4.65. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d17, d20, d22
    1: (4.7505, 2.91065, 38.8081, 0.6, 28.1468, 5.9425, 5.608, 0.919595),
    2: (30.0036, 3.70618, 6.8521, 21.6792, 4.3352, 6.5548, 13.3108, 0.899086),
    3: (82.6959, 4.65217, 2.4713, 29.6743, 2.1, 20.8569, 3.4829, 0.895793),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 7.10386e-05, -2.35652e-07, -6.02768e-09, 3.94995e-11),
    7: (0.0, 5.19819e-05, -2.33845e-06, 2.14138e-07, -4.61514e-09),
    15: (0.0, -5.19122e-04, -1.10512e-05, -6.86645e-07, 6.14679e-09),
    18: (0.0, -1.66174e-05, 1.73547e-06, -2.74789e-08, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d20, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (55.53261, 1.15, (1.84666, 23.8)),  # 1
        (34.01776, 5.331, (1.497, 81.6)),
        (-403.8957, 0.15, None),
        (29.11513, 3.4, (1.72916, 54.7)),
        (70.83043, d5, None),  # 5
        (168.6911, 1.4, (1.8047, 41)),
        (7.33612, 4.0, None),
        (-33.00469, 0.8, (1.7725, 49.6)),
        (13.76154, 0.8363, None),
        (14.29715, 2.1, (1.92286, 20.9)),  # 10
        (194.0279, d11, None),
        (INF, 1.2, None),  # 12: stop
        (6.47544, 2.0, (1.497, 81.6)),
        (109.7792, 2.6, None),
        (13.86477, 1.7, (1.84924, 23.1)),  # 15
        (-19.65073, 0.45, (1.92286, 20.9)),
        (9.76275, d17, None),
        (16.28387, 2.9, (1.60602, 57.4)),
        (-14.64065, 0.55, (1.68893, 31.2)),
        (-53.81416, d20, None),  # 20
        (INF, 0.9, (1.51633, 64)),
        (INF, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8432618B2/embodiment-7")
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
