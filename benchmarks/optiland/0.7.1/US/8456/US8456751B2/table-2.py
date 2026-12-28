"""US8456751B2/table-2: zoom lens, 12 elements, 8.6 to 15.01 mm, f/4.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d9, d23
    1: (8.6, 4.05, 87.5, 13.19, 39.99),
    2: (11.44, 4.05, 87.5, 6.74, 47.23),
    3: (15.01, 4.05, 87.5, 2.09, 56.34),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.0, -1.79213e-05, -2.20392e-08, 4.39447e-12, -4.83129e-13),
}  # fmt: skip


def rows(d9, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (62.0, 2.6, (1.804, 46.6)),  # 1
        (18.1, 15.41, None),
        (38.618, 1.8, (1.804, 46.6)),
        (14.968, 5.55, None),
        (-38.773, 1.36, (1.497, 81.5)),  # 5
        (13.721, 7.0, (1.8061, 33.3)),
        (-41.538, 1.68, None),
        (-21.935, 1.32, (1.883, 40.8)),
        (1151.046, d9, None),
        (INF, 0.3, None),  # 10
        (20.995, 2.0, (1.6727, 32.1)),
        (-147.709, 1.0, None),
        (INF, 2.0, None),  # 13: stop
        (-32.712, 0.93, (1.883, 40.8)),
        (12.947, 3.12, (1.5927, 35.3)),  # 15
        (-71.723, 0.28, None),
        (31.397, 4.6, (1.48749, 70.2)),
        (-10.807, 1.18, (1.8061, 33.3)),
        (-120.666, 0.22, None),
        (103.273, 5.01, (1.497, 81.5)),  # 20
        (-14.923, 0.33, None),
        (86.516, 2.46, (1.58313, 59.4)),
        (-49.317, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8456751B2/table-2")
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
