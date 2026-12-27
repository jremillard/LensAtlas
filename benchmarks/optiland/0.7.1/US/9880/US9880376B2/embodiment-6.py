"""US9880376B2/embodiment-6: zoom lens, 16 elements, 9.72 to 36.92 mm, f/2.4 to 3.89. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d25, d29, d31
    1: (9.72, 2.4, 40.8, 0.89, 22.2, 2.01, 2.0, 4.98),
    2: (18.49, 3.23, None, 7.78, 8.69, 4.93, 6.7, 4.0),
    3: (36.92, 3.89, None, 26.98, 3.27, 5.65, 11.28, 4.29),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.253248, -2.53982e-05, -1.06214e-07, -3.09056e-09),
    14: (210.348, 1.67348e-05, -8.65891e-08, -3.32223e-09),
    21: (-63.9018, -8.25182e-06, 3.65207e-08, -7.72772e-09),
}  # fmt: skip


def rows(d5, d11, d25, d29, d31):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (62.193, 1.4, (2.00069, 25.5)),  # 1
        (47.392, 2.52, (1.497, 81.5)),
        (109.856, 0.17, None),
        (38.294, 4.0, (1.497, 81.5)),
        (331.033, d5, None),  # 5
        (631.611, 0.79, (2.0033, 28.3)),
        (11.601, 4.61, None),
        (-24.385, 0.71, (1.53775, 74.7)),
        (34.914, 0.31, None),
        (24.629, 2.42, (1.95906, 17.5)),  # 10
        (-963.25, d11, None),
        (INF, 2.72, None),  # 12: stop
        (14.084, 2.69, (1.883, 40.8)),
        (141.55, 2.89, None),
        (35.983, 0.63, (1.84666, 23.8)),  # 15
        (11.001, 0.81, None),
        (13.593, 2.85, (1.56907, 71.3)),
        (-23.624, 0.18, None),
        (-40.946, 0.75, (1.54814, 45.8)),
        (18.323, 0.61, None),  # 20
        (69.056, 1.24, (1.883, 40.8)),
        (202.744, 1.51, None),
        (18.844, 2.99, (1.56907, 71.3)),
        (-11.886, 0.74, (1.744, 44.8)),
        (-28.652, d25, None),  # 25
        (-104.517, 0.75, (1.744, 44.8)),
        (20.89, 2.67, None),
        (87.83, 0.88, (1.95906, 17.5)),
        (180.104, d29, None),
        (21.402, 2.13, (1.59282, 68.6)),  # 30
        (69.451, d31, None),
        (INF, 3.8, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9880376B2/embodiment-6")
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
    # From surface 31, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[30:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
