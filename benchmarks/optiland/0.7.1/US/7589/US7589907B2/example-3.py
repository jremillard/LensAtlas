"""Zoom lens, 7 elements, 4.25 to 11.68 mm, f/3.65 to 6.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7

POSITIONS = {  # entrance pupil diameter, d2, d6, d13, d17
    1: (1.16438, 3.541, 3.079, 0.3, 0.499518),
    2: (1.52254, 3.208, 0.872, 2.84, 0.497091),
    3: (1.88691, 1.003, 0.3, 5.617, 0.494871),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0133, -0.0012798913, -7.5209648e-05, 2.4254458e-07, 0.0, 0.0, 0.0),
    3: (0.0, -0.034356379, 0.0022880738, 0.00012895678, -1.3520398e-05, 0.0, 0.0),
    4: (0.0, -0.043903874, 0.0054327089, -0.00046233961, 2.9832492e-05, 0.0, 0.0),
    8: (0.0, 0.0016219018, 0.00088195398, 0.0011595472, -0.00034777101, 5.4633427e-05, -1.0540766e-09),
    9: (0.0, 0.025566404, 0.010175963, -0.0027771762, 0.0032488816, 2.5040585e-13, -4.2149118e-15),
    12: (0.0, -0.006902748, 0.0003256324, 1.5715609e-05, -1.2079017e-05, -2.1238401e-08, 0.0),
    13: (0.0, -0.0090047801, 0.00045663126, -3.9476184e-05, -8.3190524e-07, -2.4490316e-07, 0.0),
    14: (0.0, 0.0019032711, -0.0023941253, 0.00011284297, 0.0, 0.0, 0.0),
    15: (0.0, 0.011502774, -0.0030580723, 0.00017547531, -3.167662e-06, 4.3843534e-08, -1.6249613e-09),
}  # fmt: skip


def rows(d2, d6, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (11.022, 0.6, 1.7725),  # 1
        (5.166, d2, None),
        (5.362, 0.577, 1.85135),
        (2.885, 0.1, None),
        (4.286, 1.022, 1.94595),  # 5
        (5.156, d6, None),
        (INF, 0.0, None),
        (2.305, 1.729, 1.66547),
        (-14.982, 0.532, None),
        (21.491, 0.4, 1.92286),  # 10
        (4.186, 2.783, None),
        (11.888, 1.114, 1.80486),
        (65.209, d13, None),
        (11.611, 0.7, 1.6028),
        (11.507, 0.323, None),  # 15
        (INF, 0.5, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7589907B2/example-3")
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
lens = build(table, epd=epd, angle=39.165)
out["ih_1"] = chief_ray_height(lens)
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
print(json.dumps(out))
