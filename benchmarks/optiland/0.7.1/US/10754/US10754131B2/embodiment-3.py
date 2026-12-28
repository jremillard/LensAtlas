"""US10754131B2/embodiment-3: zoom lens, 9 elements, 56.81 to 193.99 mm, f/4.08 to 6.49. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d4, d7, d14, d19
    1: (56.81, 4.08, 13.52, 7.37, 47.72, 12.61, 41.17),
    2: (120.0, 6.49, 6.49, 37.82, 18.82, 14.11, 68.57),
    3: (193.99, 6.49, 4.03, 57.18, 1.12, 31.85, 68.54),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -8.96996e-06, -3.38935e-09, -3.62223e-11, 4.21963e-14, 4.48442e-17),
    4: (0.0, -1.50408e-05, -1.42825e-08, -1.19349e-10, 1.98356e-13, -4.94196e-16),
    13: (0.0, 3.42631e-05, 2.75004e-07, -1.2112e-09, 1.52389e-11, -1.40085e-14),
    14: (0.0, 7.05169e-05, 4.49523e-07, -1.85681e-09, 2.99457e-11, -4.20092e-14),
}  # fmt: skip


def rows(d4, d7, d14, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (42.189, 3.17, (1.51633, 64.1)),  # 1
        (93.641, 0.5, None),
        (24.228, 3.8, (1.6308, 23.9)),
        (19.092, d4, None),
        (-50.329, 0.8, (1.6393, 44.9)),  # 5
        (29.007, 2.47, (1.85896, 22.7)),
        (65.284, d7, None),
        (INF, 2.06, None),
        (26.399, 6.74, (1.43875, 94.7)),
        (-43.395, 1.0, (2.00069, 25.5)),  # 10
        (-75.016, 6.77, None),
        (INF, 8.16, None),  # 12: stop
        (15.967, 2.69, (1.5311, 55.9)),
        (20.358, d14, None),
        (62.339, 2.34, (1.54814, 45.8)),  # 15
        (-30.778, 1.94, None),
        (-28.49, 0.7, (1.72916, 54.7)),
        (48.998, 1.0, None),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10754131B2/embodiment-3")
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
    # From surface 18, the last one with power.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(thickness for _, thickness, _ in table[17:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
