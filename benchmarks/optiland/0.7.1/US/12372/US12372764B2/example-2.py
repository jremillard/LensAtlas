"""US12372764B2/example-2: zoom lens, 11 elements, 100 to 350 mm, f/5.77 to 8.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d5, d8, d13, d17, d20
    1: (100.0, 5.77, 12.21, 16.89, 41.71, 11.14, 21.0, 53.88),
    2: (187.74, 7.05, 6.57, 59.69, 26.23, 6.27, 12.34, 82.89),
    3: (350.0, 8.24, 3.54, 92.8, 3.6, 4.09, 2.19, 117.84),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    16: (0.0, -3.77585e-05, -1.11836e-07, 2.47802e-10, -1.60309e-12, 7.41207e-15),
    17: (0.0, -3.68964e-05, -1.2756e-07, 4.90571e-10, -3.52309e-12, 1.66624e-14),
}  # fmt: skip


def rows(d5, d8, d13, d17, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (125.719, 4.61, (1.48749, 70.2)),  # 1
        (INF, 0.15, None),
        (206.094, 1.9, (1.6134, 44.3)),
        (61.613, 5.96, (1.497, 81.5)),
        (3311.719, d5, None),  # 5
        (-94.238, 1.0, (1.7725, 49.6)),
        (29.812, 2.85, (2.0509, 26.9)),
        (59.746, d8, None),
        (INF, 0.6, None),  # 9: stop
        (33.8, 5.49, (1.48749, 70.2)),  # 10
        (-59.212, 5.76, None),
        (-33.313, 1.3, (2.001, 29.1)),
        (-79.764, d13, None),
        (669.192, 3.5, (1.59282, 68.6)),
        (-38.012, 8.0, None),  # 15
        (31.365, 3.0, (1.5311, 55.9)),
        (27.194, d17, None),
        (190.513, 2.22, (1.95906, 17.5)),
        (-407.02, 0.95, (1.804, 46.5)),
        (42.702, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12372764B2/example-2")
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
