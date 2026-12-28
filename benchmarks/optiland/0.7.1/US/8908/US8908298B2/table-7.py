"""US8908298B2/table-7: zoom lens, 11 elements, 18.5 to 67.98 mm, f/4.1 to 6.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d3, d11, d17, d20
    1: (18.5, 4.1, 38.8, 2.5, 25.242, 10.581, 39.407974),
    2: (34.99, 4.9, 21.8, 22.814, 10.177, 4.746, 57.404604),
    3: (67.98, 6.1, 11.6, 46.632, 2.0, 2.955, 79.43495),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 1.691e-05, -2.846e-08, 2.941e-11),
    18: (0.0, -7.344e-05, -2.429e-07, -1.843e-09),
}  # fmt: skip


def rows(d3, d11, d17, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (83.618, 2.0, (1.80518, 25.4)),  # 1
        (51.962, 6.496, (1.6968, 55.5)),
        (527.075, d3, None),
        (384.913, 1.3, (1.7725, 49.6)),
        (14.5, 4.648, None),  # 5
        (59.867, 1.2, (1.7725, 49.6)),
        (20.347, 1.986, None),
        (21.336, 4.19, (1.84666, 23.8)),
        (182.135, 4.215, None),
        (-34.291, 1.1, (1.7725, 49.6)),  # 10
        (-102.839, d11, None),
        (INF, 1.5, None),  # 12: stop
        (22.972, 2.825, (1.48749, 70.2)),
        (-35.076, 3.799, None),
        (33.319, 5.0, (1.48749, 70.2)),  # 15
        (-15.587, 1.0, (1.845, 40.9)),
        (135.438, d17, None),
        (-25.5, 5.314, (1.48749, 70.4)),
        (-11.278, 1.2, (1.805, 25.4)),
        (-13.128, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8908298B2/table-7")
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
