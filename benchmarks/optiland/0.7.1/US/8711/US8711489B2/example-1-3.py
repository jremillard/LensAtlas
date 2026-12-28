"""US8711489B2/example-1-3: zoom lens, 10 elements, 12.242 to 48.955 mm, f/3.57 to 6.43. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d6, d8, d15, d17
    1: (12.242, 3.57, 44.89, 5.5737, 31.0492, 2.0, 10.2852),
    2: (24.488, 4.79, None, 6.8731, 13.9977, 4.8188, 23.2185),
    3: (48.955, 6.43, None, 5.6229, 1.5, 17.3305, 24.4548),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 3.337e-06, 2.0165e-08, -1.0212e-09, 5.4041e-12, -8.9913e-15),
    4: (-1.4987, 1.9557e-05, 2.3806e-08, -2.9483e-09, 1.8044e-11, -3.8073e-14),
    9: (-0.3907, -6.9351e-06, -5.4996e-08, 1.7195e-09, 0.0, 0.0),
    10: (-1.7574, 4.1334e-05, -1.3416e-07, 1.899e-09, 0.0, 0.0),
    16: (202.728, 1.7522e-04, -1.6346e-05, 9.6613e-07, -2.8814e-08, 3.2583e-10),
    17: (3.6836, 1.5822e-04, -1.705e-05, 9.1924e-07, -2.5812e-08, 2.7439e-10),
}  # fmt: skip


def rows(d6, d8, d15, d17):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (35.278, 1.5, (1.7725, 49.6)),  # 1
        (15.8293, 6.79, None),
        (57.6, 1.5, (1.58313, 59.38)),
        (14.2261, 5.19, None),
        (26.3919, 4.36, (1.84666, 23.78)),  # 5
        (7000.0, d6, None),
        (-31.1517, 0.8, (1.804, 46.57)),
        (-2000.0, d8, None),
        (15.5216, 3.77, (1.6935, 53.21)),
        (-50.1195, 1.5, None),  # 10
        (INF, 1.0, None),  # 11: stop
        (39.2759, 2.67, (1.48749, 70.23)),
        (270.4115, 0.8, (1.90366, 31.32)),
        (10.0543, 3.86, (1.48749, 70.23)),
        (-21.2114, d15, None),  # 15
        (-492.9354, 1.0, (1.6935, 53.21)),
        (20.7531, d17, None),
        (-86.4143, 3.7, (1.92286, 18.9)),
        (-32.09, 10.7674, None),
        (INF, 4.08, (1.51633, 64.14)),  # 20
        (INF, 0.745, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8711489B2/example-1-3")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
