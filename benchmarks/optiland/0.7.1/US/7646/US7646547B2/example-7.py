"""US7646547B2/example-7: zoom lens, 7 elements, 6.8 to 19.6 mm, f/3.02 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4

POSITIONS = {  # focal length, F-number, half field, d3, d10, d12
    1: (6.8, 3.02, 32.005, 10.54, 3.08, 2.35),
    2: (13.73, 4.68, None, 3.85, 10.13, 1.72),
    3: (19.6, 6.0, None, 1.59, 15.15, 1.49),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.92159e-04, 4.30887e-06, -1.22142e-07, 1.24604e-10),
    2: (-0.594, 5.50339e-05, -2.06673e-05, 5.14911e-07, 0.0),
    3: (0.0, -1.07581e-05, 0.0, 0.0, 0.0),
    5: (0.0, -5.46476e-06, 4.75856e-05, -8.22022e-06, 5.24732e-07),
    7: (0.0, 9.79257e-04, 3.00855e-05, -2.56486e-06, 1.36875e-07),
    12: (0.0, 7.34585e-04, -2.93842e-05, 8.41145e-07, -9.79956e-09),
}  # fmt: skip


def rows(d3, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-13.115, 0.5, (1.497, 81.54)),  # 1
        (13.089, 1.15, (1.84666, 23.78)),
        (19.241, d3, None),
        (INF, -0.04, None),  # 4: stop
        (8.477, 1.6, (1.72916, 54.68)),  # 5
        (-12.993, 1.2, (1.497, 81.54)),
        (22.664, 0.1, None),
        (6.856, 1.75, (1.83481, 42.71)),
        (-11.411, 1.79, (1.80518, 25.42)),
        (4.409, d10, None),  # 10
        (25.0, 1.9, (1.8061, 40.92)),
        (-11.147, d12, None),
        (INF, 0.4, (1.54771, 62.84)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 15
        (INF, 0.42, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7646547B2/example-7")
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
    # From surface 12, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[11:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
