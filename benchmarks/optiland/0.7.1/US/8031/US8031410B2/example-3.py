"""US8031410B2/example-3: zoom lens, 7 elements, 5 to 21.73 mm, f/2.8 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13
    1: (5.0, 2.8, 42.325, 16.08, 7.07, 0.1),
    2: (11.5, 4.05, None, 4.39, 7.55, 4.45),
    3: (21.73, 6.0, None, 0.1, 8.25, 11.01),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.20058e-04, 3.10909e-05, -7.92171e-07, 6.10314e-09),
    2: (0.0, -1.12448e-03, 3.27663e-05, 8.21328e-07, -5.94616e-08),
    3: (0.0, -8.0054e-04, 6.76366e-07, 0.0, 0.0),
    4: (0.0, -7.01577e-04, -3.25633e-06, 0.0, 0.0),
    6: (-0.352, -3.72388e-04, 3.72034e-06, -2.32283e-07, 0.0),
    12: (-0.313, -4.13323e-04, -2.24764e-05, -1.05345e-07, -1.09212e-07),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (-500.0, 0.7, (1.85135, 40.1)),  # 1
        (5.874, 1.9, None),
        (14.795, 1.73, (2.1022, 16.8)),
        (40.47, d4, None),
        (INF, 0.0, None),  # 5: stop
        (5.566, 2.4, (1.51633, 64.14)),
        (22.306, 0.5, (1.90366, 31.32)),
        (5.05, 2.15, (1.60738, 56.81)),
        (-23.492, 0.1, None),
        (15.155, 1.57, (1.497, 81.54)),  # 10
        (-32.396, d11, None),
        (-3.4, 1.0, (1.497, 81.54)),
        (-5.534, d13, None),
        (INF, 0.5, (1.53996, 59.45)),
        (INF, 0.5, None),  # 15
        (INF, 0.49, (1.51633, 64.14)),
        (INF, 0.36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8031410B2/example-3")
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
    # From surface 13, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[12:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
