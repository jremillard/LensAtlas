"""US8576494B2/embodiment-3: zoom lens, 24 elements, 8 to 132 mm, f/1.88 to 2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 26

POSITIONS = {  # focal length, F-number, half field, d13, d22, d25, d46
    1: (8.0, 1.88, 34.51, 0.84, 39.52, 5.26, 7.523575),
    2: (32.48, 1.88, 9.61, 30.43, 5.91, 9.28, 7.53482),
    3: (132.0, 2.5, 2.39, 42.64, 1.79, 1.19, 7.497605),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    14: (-5092.01, -1.42185e-06, 4.01061e-05, -1.92628e-06, -1.55724e-08, 2.21013e-08, -4.42447e-09, 4.05526e-10, -7.21946e-12, -1.17668e-12, 5.26878e-14),
}  # fmt: skip


def rows(d13, d22, d25, d46):
    """Surfaces 1 to 46: radius, thickness, (index, Abbe number)."""
    return [
        (-311.357, 2.2, (1.84666, 23.8)),  # 1
        (149.755, 2.59, None),
        (229.221, 2.2, (1.84666, 23.8)),
        (85.557, 12.56, (1.43875, 95)),
        (-176.215, 0.5, None),  # 5
        (215.031, 4.91, (1.94087, 17.4)),
        (1349.482, 6.76, None),
        (153.86, 5.2, (1.43387, 95.1)),
        (-3649.48, 0.15, None),
        (89.29, 9.53, (1.43387, 95.1)),  # 10
        (-244.511, 0.15, None),
        (56.462, 6.18, (1.755, 52.3)),
        (148.903, d13, None),
        (362.476, 1.0, (1.883, 40.8)),
        (12.455, 5.86, None),  # 15
        (-23.132, 4.67, (1.92286, 18.9)),
        (-12.814, 0.75, (1.883, 40.8)),
        (123.434, 0.3, None),
        (39.242, 4.73, (1.65412, 39.7)),
        (-26.843, 1.2, None),  # 20
        (-16.671, 0.75, (1.883, 40.8)),
        (-22.506, d22, None),
        (-24.069, 0.75, (1.755, 52.3)),
        (49.851, 2.91, (1.84649, 23.9)),
        (-285.87, d25, None),  # 25
        (INF, 1.63, None),  # 26: stop
        (164.927, 4.71, (1.67003, 47.2)),
        (-34.6, 0.2, None),
        (59.197, 3.63, (1.48749, 70.2)),
        (-163.584, 0.15, None),  # 30
        (75.454, 5.89, (1.50127, 56.5)),
        (-31.119, 1.2, (1.883, 40.8)),
        (1000.656, 32.0, None),
        (69.168, 6.29, (1.497, 81.5)),
        (-37.293, 0.47, None),  # 35
        (-66.586, 1.4, (1.83403, 37.2)),
        (24.164, 6.83, (1.48749, 70.2)),
        (-433.599, 2.67, None),
        (56.136, 6.23, (1.50127, 56.5)),
        (-27.775, 1.4, (1.883, 40.8)),  # 40
        (-63.618, 1.4, None),
        (39.02, 4.31, (1.50127, 56.5)),
        (-109.144, 4.0, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.2)),  # 45
        (INF, d46, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8576494B2/embodiment-3")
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
