"""Zoom lens, 10 elements, 16.48 to 48.5 mm, f/3.61 to 6.36. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9

POSITIONS = {  # entrance pupil diameter, d5, d14, d16, d18
    1: (4.5651, 24.17, 5.33, 3.62, 9.905783),
    2: (6.66667, 6.25, 10.82, 9.75, 9.910404),
    3: (7.62579, 2.0, 13.69, 14.82, 9.929109),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 5.57659e-05, 1.55222e-07, -1.40739e-10, 6.89982e-13),
    6: (0.0, -1.51464e-05, -2.85919e-08, -4.84293e-10, -8.67521e-12),
    13: (0.0, -7.39652e-05, -1.6402e-06, 1.08994e-07, -1.80154e-09),
    15: (0.0, -0.000245378, 2.50287e-06, -2.00932e-08, 1.64201e-10),
    16: (0.0, -0.000207691, 2.92258e-06, -2.50531e-08, 1.04781e-10),
}  # fmt: skip


def rows(d5, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (125.7973, 1.2, 1.83481),  # 1
        (13.4148, 0.1, 1.56093),
        (12.2663, 4.97, None),
        (17.5162, 2.47, 1.92286),
        (25.3582, d5, None),  # 5
        (19.6694, 1.0, 1.83441),
        (14.6517, 3.3, 1.755),
        (162.3331, 1.5, None),
        (INF, 1.9, None),
        (9.4378, 0.7, 1.953747),  # 10
        (6.7335, 4.0, 1.496997),
        (-32.9446, 1.4, None),
        (18.1461, 0.9, 1.801387),
        (9.6929, d14, None),
        (-34.3749, 1.0, 1.801387),  # 15
        (40.0, d16, None),
        (-176.2842, 4.5, 1.953747),
        (-28.4688, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US11966032B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=16.075)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
