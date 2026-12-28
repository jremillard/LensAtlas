"""US12360349B2/example-3: zoom lens, 14 elements, 9.29 to 17.45 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d10, d22, d24
    1: (9.29, 4.12, 63.94, 20.2, 2.53, 16.71),
    2: (13.3, 4.12, 56.38, 8.4, 4.9, 19.85),
    3: (17.45, 4.12, 51.11, 1.84, 7.27, 23.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.92621e-05, -1.86286e-08, -8.89542e-11, 4.12893e-13, -5.43799e-16, 2.32884e-19),
    2: (-3.02767, 6.83449e-05, -8.55642e-08, 7.17943e-10, -6.79416e-12, 2.8484e-14, -3.8625e-17),
    23: (0.0, -3.68849e-05, 9.41564e-09, 1.1434e-09, -1.58117e-11, 8.24714e-14, 0.0),
}  # fmt: skip


def rows(d10, d22, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (41.524, 2.0, (1.7949, 47.8)),  # 1
        (18.041, 5.22, None),
        (27.945, 1.2, (2.001, 29.1)),
        (14.785, 5.44, None),
        (40.461, 1.0, (1.72916, 54.7)),  # 5
        (16.136, 6.21, None),
        (-32.454, 0.8, (1.497, 81.5)),
        (21.581, 0.2, None),
        (21.295, 5.64, (1.74171, 35.7)),
        (-54.446, d10, None),  # 10
        (INF, 1.29, None),  # 11: stop
        (17.175, 1.0, (1.98612, 16.5)),
        (12.309, 5.39, (1.51742, 52.4)),
        (-16.21, 1.0, (1.90043, 37.4)),
        (13.455, 5.9, (1.8081, 22.8)),  # 15
        (-33.138, 0.15, None),
        (14.137, 1.2, (2.0509, 26.9)),
        (10.995, 8.0, (1.497, 81.5)),
        (-39.495, 0.15, None),
        (22.991, 1.2, (1.95375, 32.3)),  # 20
        (9.977, 11.97, (1.43875, 94.7)),
        (-106.448, d22, None),
        (55.339, 1.2, (2.001, 29.1)),
        (29.465, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12360349B2/example-3")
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
