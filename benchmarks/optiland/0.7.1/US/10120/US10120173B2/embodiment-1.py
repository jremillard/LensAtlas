"""US10120173B2/embodiment-1: zoom lens, 13 elements, 10.6 to 206.68 mm, f/3.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d15, d16, d22, d25
    1: (10.6, 3.61, 36.1, 1.07, 58.3, 33.67, 2.17, 26.35),
    2: (72.07, 3.61, None, 44.12, 15.25, 9.17, 19.78, 33.24),
    3: (206.68, 3.61, None, 54.88, 4.48, 1.4, 48.41, 12.38),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (5.23415, -3.11189e-07, 1.59319e-09, 2.96297e-11),
    13: (218.962, -8.66971e-06, -3.38267e-08, 1.92247e-11),
    14: (16.282, -1.32117e-06, -9.87946e-09, -2.47899e-12),
    15: (-1.70303, 1.62089e-06, 1.49766e-08, -5.46582e-12),
    17: (-0.251602, -2.46794e-06, 8.49427e-10, -5.03456e-12),
    21: (0.149921, 3.83415e-07, 1.35245e-08, 8.58053e-11),
}  # fmt: skip


def rows(d7, d15, d16, d22, d25):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (205.771, 2.43, (1.88202, 37.2)),  # 1
        (76.326, 8.5, (1.497, 81.5)),
        (-554.86, 0.17, None),
        (83.963, 4.95, (1.497, 81.5)),
        (471.683, 0.17, None),  # 5
        (60.944, 6.4, (1.497, 81.5)),
        (338.896, d7, None),
        (779.821, 1.29, (1.816, 46.6)),
        (20.025, 6.0, None),
        (-409.205, 1.01, (1.7552, 27.5)),  # 10
        (51.248, 4.19, None),
        (-44.288, 1.38, (1.76182, 26.5)),
        (303.515, 2.19, None),
        (80.056, 3.72, (1.95906, 17.5)),
        (-81.66, d15, None),  # 15
        (INF, d16, None),  # 16: stop
        (22.03, 2.71, (1.713, 53.9)),
        (89.912, 12.28, None),
        (995.895, 0.68, (1.801, 35)),
        (19.475, 2.23, None),  # 20
        (30.346, 3.8, (1.43875, 94.9)),
        (-44.887, d22, None),
        (36.031, 6.83, (1.55332, 71.7)),
        (-31.566, 0.95, (1.8, 29.8)),
        (-60.832, d25, None),  # 25
        (INF, 5.41, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10120173B2/embodiment-1")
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
