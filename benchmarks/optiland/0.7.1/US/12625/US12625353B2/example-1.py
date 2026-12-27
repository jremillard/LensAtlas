"""US12625353B2/example-1: zoom lens, 11 elements, 14.4 to 29.1 mm, f/4.1 to 6.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d15, d19
    1: (14.4, 4.1, 43.34, 16.23, 1.45, 3.98),
    2: (20.23, 5.04, None, 8.82, 2.48, 10.37),
    3: (29.1, 6.4, None, 1.41, 6.02, 14.24),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -8.12193e-05, 8.99724e-07, -1.19209e-08),
    4: (0.0, -1.2841e-04, 3.6915e-07, -1.09948e-08),
    18: (0.0, 2.77887e-04, 6.15575e-06, -2.56537e-08),
    19: (0.0, 2.14784e-04, 3.85389e-06, -2.47687e-08),
}  # fmt: skip


def rows(d6, d15, d19):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (235.833, 1.0, (1.7725, 49.6)),  # 1
        (10.085, 4.16, None),
        (-895.559, 2.5, (1.5311, 55.9)),
        (44.647, 1.74, None),
        (64.099, 1.78, (2.0509, 26.9)),  # 5
        (-162.178, d6, None),
        (-459.615, 2.29, (1.48749, 70.2)),
        (-33.943, 4.0, None),
        (18.56, 3.57, (1.6968, 55.5)),
        (-16.15, 1.0, (1.90043, 37.4)),  # 10
        (-62.644, 1.84, None),
        (INF, 4.68, None),  # 12: stop
        (25.922, 1.0, (1.83481, 42.7)),
        (8.456, 4.21, (1.497, 81.5)),
        (-26.343, d15, None),  # 15
        (-34.878, 0.8, (1.61772, 49.8)),
        (139.823, 4.14, None),
        (-9.417, 2.0, (1.5311, 55.9)),
        (-12.991, d19, None),
        (-120.0, 4.63, (1.63854, 55.4)),  # 20
        (-24.348, 11.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12625353B2/example-1")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
