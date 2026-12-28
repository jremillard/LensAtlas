"""US7616386B2/example-6: zoom lens, 11 elements, 3.5 to 130 mm, f/1.44 to 4.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d18, d21
    1: (3.5003, 1.44, 32.51, 0.65, 24.65644, 13.94613, 6.00607),
    2: (13.6219, 2.18, 9.38, 14.36067, 10.94577, 7.49367, 12.45854),
    3: (129.9995, 4.45, 1.07, 23.1265, 2.17994, 17.25271, 2.6995),
}

ASPHERES = {  # surface: K, A5, A6, ... A13
    15: (-0.87547, -1.50137e-07, 0.0, -9.41021e-08, 0.0, 4.38545e-09, 0.0, -4.74233e-11, 0.0, 4.76488e-14),
    16: (-10.6523, -4.77242e-06, 0.0, 2.5806e-07, 0.0, -2.61728e-09, 0.0, -6.1595e-13, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d18, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (46.17511, 1.45, (2.18, 30)),  # 1
        (24.00867, 5.8, (1.83, 59)),
        (237.51436, 0.15, None),
        (24.05337, 3.5, (1.83, 55.5)),
        (68.08192, d5, None),  # 5
        (24.47196, 0.7, (2.0033, 28.3)),
        (4.62238, 2.65, None),
        (-16.14275, 0.55, (1.882997, 40.8)),
        (36.29418, 0.45, None),
        (9.84248, 2.3, (1.92286, 18.9)),  # 10
        (-31.05346, 0.19625, None),
        (-17.3744, 0.5, (1.772499, 49.6)),
        (18.8544, d13, None),
        (INF, 0.6, None),  # 14: stop
        (11.58017, 5.5, (1.6935, 53.2)),  # 15
        (-18.33363, 0.15, None),
        (67.16966, 0.8, (1.84666, 23.9)),
        (12.28976, d18, None),
        (14.60839, 3.85, (1.517417, 52.4)),
        (-7.46088, 0.5, (1.84666, 23.9)),  # 20
        (-12.39644, d21, None),
        (INF, 2.5, (1.51633, 64.1)),
        (INF, 2.59528, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7616386B2/example-6")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
