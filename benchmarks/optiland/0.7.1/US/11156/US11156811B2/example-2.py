"""US11156811B2/example-2: zoom lens, 21 elements, 24.72 to 232.8 mm, f/4.12 to 6.41. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d24, d31, d34, d37
    1: (24.72, 4.12, 37.55, 1.34, 22.25, 8.46, 3.73, 15.54, 15.78),
    2: (85.0, 5.66, 14.28, 32.74, 8.64, 3.21, 4.64, 14.63, 45.06),
    3: (232.8, 6.41, 5.31, 59.28, 2.35, 1.0, 1.5, 17.77, 57.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    25: (0.0, -3.69428e-06, -1.81514e-07, 1.12707e-09, -1.37724e-11, 4.19334e-14),
    26: (0.0, 2.68822e-05, -1.85641e-07, 9.59349e-10, -1.18429e-11, 3.67346e-14),
}  # fmt: skip


def rows(d5, d13, d24, d31, d34, d37):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (131.399, 1.85, (1.90366, 31.3)),  # 1
        (68.561, 8.49, (1.497, 81.5)),
        (-730.653, 0.15, None),
        (68.792, 6.48, (1.618, 63.4)),
        (664.437, d5, None),  # 5
        (243.528, 1.28, (1.8515, 40.8)),
        (20.583, 4.73, None),
        (-56.381, 1.09, (1.8515, 40.8)),
        (45.818, 0.46, None),
        (35.871, 4.51, (1.92286, 20.9)),  # 10
        (-61.247, 0.84, None),
        (-32.368, 1.03, (1.7725, 49.6)),
        (821.472, d13, None),
        (INF, 0.35, None),  # 14: stop
        (27.034, 3.05, (1.76182, 26.5)),  # 15
        (-852.68, 0.15, None),
        (19.84, 3.53, (1.58144, 40.8)),
        (INF, 0.82, (2.001, 29.1)),
        (20.522, 2.7, None),
        (35.803, 0.8, (2.00069, 25.5)),  # 20
        (18.888, 3.99, (1.72, 43.7)),
        (-63.451, 2.27, None),
        (-26.036, 0.8, (2.001, 29.1)),
        (-164.761, d24, None),
        (45.628, 2.42, (1.5311, 55.9)),  # 25
        (246.555, 0.9, None),
        (-170.519, 1.25, (1.85478, 24.8)),
        (170.589, 5.53, (1.59282, 68.6)),
        (-26.647, 0.15, None),
        (45.538, 6.19, (1.497, 81.5)),  # 30
        (-45.788, d31, None),
        (93.245, 1.81, (1.80518, 25.4)),
        (304.63, 1.1, (1.63854, 55.4)),
        (23.508, d34, None),
        (-53.59, 1.28, (1.83481, 42.7)),  # 35
        (53.854, 4.88, (1.84666, 23.8)),
        (-109.597, d37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11156811B2/example-2")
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
