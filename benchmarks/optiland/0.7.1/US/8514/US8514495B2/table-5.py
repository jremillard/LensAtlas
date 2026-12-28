"""US8514495B2/table-5: zoom lens, 6 elements, 3.01 to 8.63 mm, f/3.5 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d9, d11, d13
    1: (3.01, 3.5, 42.7, 7.523, 1.962, 1.3113, 1.004606),
    2: (5.06, 4.6, 26.2, 3.751, 5.776, 1.269, 1.004941),
    3: (8.63, 5.9, 15.4, 0.3, 0.997, 9.499, 1.004897),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.39e-03, 4.593e-04, -5.055e-05, 9.365e-06),
    4: (0.0, -8.829e-04, 1.191e-04, 4.734e-05, -7.808e-06),
    6: (0.0, -3.801e-03, 0.0, 0.0, 0.0),
    7: (0.0, 1.078e-03, 0.0, 0.0, 0.0),
    10: (0.0, -5.986e-03, 1.289e-03, -3.152e-05, 0.0),
    11: (0.0, -6.037e-03, 8.594e-04, 1.647e-05, 0.0),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, (index, Abbe number)."""
    return [
        (-516.136, 0.5, (1.6968, 55.5)),  # 1
        (2.884, 1.112, None),
        (10.314, 4.347, (1.63548, 23.9)),
        (84.904, d4, None),
        (INF, 0.0, None),  # 5: stop
        (4.821, 2.744, (1.55332, 71.7)),
        (-4.935, 0.4, None),
        (10.113, 0.672, (1.60641, 27.2)),
        (3.454, d9, None),
        (INF, 0.996, (1.54358, 55.7)),  # 10
        (-15.651, d11, None),
        (12.565, 4.423, (1.60641, 27.2)),
        (10.0, d13, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8514495B2/table-5")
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
