"""US10095010B2/embodiment-5: zoom lens, 18 elements, 8.3 to 166 mm, f/2.7 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d13, d15, d16, d22, d25, d28
    1: (8.3, 2.7, 37.84, 0.9, 0.72, 40.43, 20.51, 3.18, 2.08, 12.6),
    2: (55.0, 4.8, 7.67, 28.55, 0.39, 13.11, 2.62, 6.32, 15.14, 14.28),
    3: (166.0, 5.6, 2.56, 40.4, 0.75, 0.9, 0.5, 0.19, 18.63, 19.06),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (-12980.2, -1.94184e-05, -4.52184e-07, 2.68202e-09),
    11: (3.92504, -5.17436e-05, -4.94444e-07, 2.85052e-09),
    17: (-1.29155, 2.4598e-05, 1.39905e-08, 2.36716e-10),
    18: (-157.864, 9.94581e-06, 2.50437e-08, -2.04376e-11),
}  # fmt: skip


def rows(d7, d13, d15, d16, d22, d25, d28):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (113.294, 1.62, (1.90366, 31.3)),  # 1
        (47.534, 6.94, (1.43875, 94.9)),
        (-379.596, 0.17, None),
        (47.353, 3.47, (1.497, 81.5)),
        (147.758, 0.17, None),  # 5
        (64.779, 2.5, (1.816, 46.6)),
        (239.7, d7, None),
        (-679.065, 0.9, (1.883, 40.8)),
        (13.196, 4.44, None),
        (1398.192, 1.0, (1.58313, 59.4)),  # 10
        (45.625, 3.21, None),
        (-16.786, 0.6, (1.43875, 94.9)),
        (171.843, d13, None),
        (91.324, 2.42, (1.92286, 18.9)),
        (-68.622, d15, None),  # 15
        (INF, d16, None),  # 16: stop
        (16.709, 4.5, (1.618, 63.3)),
        (-117.345, 4.54, None),
        (218.578, 0.63, (1.883, 40.8)),
        (16.108, 0.67, None),  # 20
        (20.453, 3.8, (1.43875, 94.9)),
        (-25.105, d22, None),
        (16.7, 0.6, (1.95375, 32.3)),
        (13.042, 2.34, (1.48749, 70.2)),
        (101.262, d25, None),  # 25
        (412.526, 1.69, (1.80809, 22.8)),
        (-25.07, 0.82, (1.8044, 39.6)),
        (16.975, d28, None),
        (75.103, 3.57, (1.48749, 70.2)),
        (-25.288, 0.73, (2.00069, 25.5)),  # 30
        (-50.092, 0.17, None),
        (33.179, 4.03, (1.48749, 70.2)),
        (-37.573, 4.97, None),
        (INF, 1.8, (1.51633, 64.1)),
        (INF, 7.27, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10095010B2/embodiment-5")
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
    # From surface 33, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[32:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
