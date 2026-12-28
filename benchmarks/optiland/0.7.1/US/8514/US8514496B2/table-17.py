"""US8514496B2/table-17: zoom lens, 14 elements, 18.6 to 131.05 mm, f/3.6 to 5.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d20, d25
    1: (18.6, 3.6, 38.31, 1.73, 19.195, 7.251, 41.059084),
    2: (70.06, 5.17, 11.17, 33.08, 5.917, 2.714, 66.499665),
    3: (131.05, 5.75, 6.07, 44.978, 1.29, 2.0, 75.555694),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.547e-05, -1.143e-07, 4.88e-10, -1.036e-12),
    25: (0.0, 1.857e-05, 3.422e-08, 3.102e-11, 0.0),
}  # fmt: skip


def rows(d5, d14, d20, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (112.862, 1.8, (1.80518, 25.5)),  # 1
        (59.624, 9.047, (1.48749, 70.4)),
        (-247.174, 0.15, None),
        (45.827, 4.937, (1.62644, 60.1)),
        (106.7, d5, None),  # 5
        (139.249, 0.1, (1.52972, 42.7)),
        (90.086, 1.25, (1.81115, 45.6)),
        (11.669, 5.892, None),
        (-28.92, 1.22, (1.78251, 48.6)),
        (30.875, 0.1, None),  # 10
        (24.032, 4.191, (1.80518, 25.5)),
        (-24.323, 0.692, None),
        (-18.23, 1.25, (1.83481, 42.7)),
        (-49.487, d14, None),
        (INF, 0.5, None),  # 15: stop
        (50.205, 2.054, (1.48749, 70.4)),
        (-165.189, 0.5, None),
        (33.003, 4.124, (1.497, 81.6)),
        (-21.047, 1.3, (1.70092, 41.3)),
        (-3917.242, d20, None),  # 20
        (29.003, 3.843, (1.56935, 46.7)),
        (-93.324, 4.531, None),
        (196.599, 1.3, (1.83481, 37.1)),
        (14.907, 4.5, (1.58636, 60.9)),
        (-54.56, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8514496B2/table-17")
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
