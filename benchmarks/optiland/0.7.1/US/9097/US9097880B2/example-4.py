"""US9097880B2/example-4: zoom lens, 8 elements, 18.2 to 52.1 mm, f/3.61 to 6.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d5, d12, d14, d16, d20
    1: (18.2, 3.61, 36.77, 24.56, 1.46, 9.07, 2.73, 8.7, 0.478111),
    2: (35.16, 5.15, 21.15, 7.98, 0.69, 8.42, 3.08, 19.13, 0.484681),
    3: (52.1, 6.7, 14.63, 2.71, -0.07, 8.1, 3.26, 29.42, 0.432879),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 9.36719e-07, -3.21408e-08, 1.76026e-10, -2.59875e-12),
    6: (0.0, 4.22453e-05, 4.59342e-07, 1.33646e-08, 0.0),
    12: (0.0, 3.16055e-04, 2.64693e-06, 1.15951e-07, 0.0),
}  # fmt: skip


def rows(d4, d5, d12, d14, d16, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (474.91, 2.0, (1.88202, 37.2)),  # 1
        (14.42, 2.55, None),
        (17.336, 3.0, (1.92286, 20.9)),
        (32.217, d4, None),
        (INF, d5, None),  # 5: stop
        (10.51, 3.0, (1.6935, 53.2)),
        (28.553, 0.22, None),
        (14.847, 2.9, (1.55332, 71.7)),
        (-22.268, 0.7, (1.76182, 26.5)),
        (30.733, 0.87, None),  # 10
        (-86.184, 0.9, (1.7433, 49.3)),
        (-1723.71, d12, None),
        (452.22, 2.0, (1.80518, 25.4)),
        (-36.074, d14, None),
        (-14.559, 0.9, (1.804, 46.6)),  # 15
        (-40.088, d16, None),
        (INF, 1.2, (1.51633, 64.1)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9097880B2/example-4")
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
