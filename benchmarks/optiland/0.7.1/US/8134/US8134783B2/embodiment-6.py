"""US8134783B2/embodiment-6: zoom lens, 15 elements, 24.9 to 102.02 mm, f/3.62 to 5.82. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d19, d22, d28
    1: (24.9, 3.62, 40.98, 1.4, 11.05, 1.43, 12.56, 38.5),
    2: (57.31, 4.91, 20.68, 19.07, 4.86, 8.8, 5.18, 46.21),
    3: (102.02, 5.82, 11.97, 30.1, 1.49, 12.79, 1.19, 51.35),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    27: (0.0, 1.46741e-05, -1.27914e-05, 0.0, 2.89752e-09, 0.0, -8.58172e-11, 0.0, 2.69813e-13),
}  # fmt: skip


def rows(d5, d13, d19, d22, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (107.999, 2.0, (1.8466, 23.4)),  # 1
        (47.046, 7.1, (1.6516, 58.5)),
        (420.921, 0.15, None),
        (41.785, 4.57, (1.7725, 49.6)),
        (98.031, d5, None),  # 5
        (59.864, 1.2, (1.8061, 40.9)),
        (11.552, 4.9, None),
        (-59.265, 1.1, (1.804, 46.6)),
        (27.044, 0.12, None),
        (19.461, 3.6, (1.84666, 23.8)),  # 10
        (-43.915, 0.34, None),
        (-32.736, 1.1, (1.83481, 42.7)),
        (85.194, d13, None),
        (INF, 0.54, None),  # 14: stop
        (25.01, 1.1, (1.84666, 23.8)),  # 15
        (14.218, 3.5, (1.51633, 64.1)),
        (-103.599, 0.15, None),
        (38.687, 2.3, (1.713, 53.9)),
        (-45.619, d19, None),
        (-32.294, 3.1, (1.80518, 25.4)),  # 20
        (-16.435, 1.2, (1.804, 46.6)),
        (172.236, d22, None),
        (49.504, 6.9, (1.48749, 70.2)),
        (-28.249, 0.15, None),
        (70.619, 5.0, (1.60311, 60.6)),  # 25
        (-41.413, 3.29, None),
        (-27.525, 1.5, (1.84666, 23.8)),
        (-336.482, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8134783B2/embodiment-6")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
