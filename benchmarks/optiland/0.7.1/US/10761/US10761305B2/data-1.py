"""US10761305B2/data-1: zoom lens, 12 elements, 9.06 to 42.68 mm, f/2.06 to 4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d10, d16, d18, d21, d23
    1: (9.06, 2.06, 35.52, 0.3, 11.11, 5.69, 2.62, 1.47, 3.17, 6.06),
    2: (20.45, 3.09, 20.52, 8.09, 2.47, 3.44, 2.84, 3.63, 1.82, 12.67),
    3: (42.68, 4.12, 10.47, 16.91, 0.7, 1.2, 1.2, 8.84, 8.26, 10.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.31742e-05, -4.55564e-07, -4.19545e-09, 9.51074e-11),
    11: (0.0, -5.73243e-05, 2.32783e-07, 0.0, 0.0),
    12: (0.0, 1.51306e-05, 3.0592e-07, 1.25557e-09, -1.61164e-11),
    21: (0.0, 4.29039e-05, -4.64752e-07, 2.32581e-08, -4.09714e-10),
}  # fmt: skip


def rows(d3, d9, d10, d16, d18, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (35.748, 0.8, (1.94595, 18)),  # 1
        (25.706, 3.3, (1.8042, 46.5)),
        (543.18, d3, None),
        (80.064, 0.7, (1.77444, 49.2)),
        (9.248, 5.71, None),  # 5
        (-15.545, 0.4, (1.72897, 54.1)),
        (110.339, 0.1, None),
        (41.819, 1.06, (1.95906, 17.5)),
        (-138.749, d9, None),
        (INF, d10, None),  # 10: stop
        (13.691, 3.03, (1.72933, 54)),
        (-42.93, 0.1, None),
        (9.121, 2.43, (1.815, 43.9)),
        (34.741, 0.4, (1.85478, 24.8)),
        (6.849, 2.59, None),  # 15
        (INF, d16, None),
        (30.04, 1.66, (1.497, 81.5)),
        (-35.458, d18, None),
        (-16.381, 1.77, (1.48749, 70.2)),
        (-8.842, 0.4, (1.83481, 42.7)),  # 20
        (-26.61, d21, None),
        (22.374, 3.14, (1.58137, 52.5)),
        (-52.492, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10761305B2/data-1")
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
