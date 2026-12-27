"""US7724448B2/example-3: zoom lens, 8 elements, 5.1 to 48.56 mm, f/6.01 to 11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d13, d15
    1: (5.1, 6.01, 38.96, 0.3, 9.19, 1.77, 7.4),
    2: (14.24, 8.67, None, 4.73, 3.81, 9.91, 7.89),
    3: (48.56, 11.0, None, 11.21, 0.3, 15.36, 0.13),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.79166e-05, -9.61223e-08, 0.0, 0.0),
    4: (0.0, 6.02597e-04, -3.67937e-05, 9.10591e-07, -7.79624e-09),
    5: (0.0, 6.24667e-04, 6.02647e-05, -2.20783e-06, -1.71665e-08),
    6: (0.0, 9.3386e-04, 3.93633e-05, 0.0, 0.0),
    10: (0.0, -2.4442e-03, -1.76979e-05, -3.796e-06, -7.36605e-08),
    11: (0.0, 1.9865e-04, -4.57669e-05, 2.54073e-06, -2.62988e-08),
    14: (0.0, 1.16049e-03, -2.06578e-05, 0.0, 0.0),
    15: (0.0, 1.54681e-03, -7.3355e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d8, d13, d15):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (16.468, 0.6, (1.94595, 17.98)),  # 1
        (11.669, 4.0, (1.7725, 49.6)),
        (-298.514, d3, None),
        (-35.694, 0.5, (1.83481, 42.71)),
        (5.25, 1.5, None),  # 5
        (41.185, 0.5, (1.7725, 49.6)),
        (6.7, 1.6, (1.94595, 17.98)),
        (21.527, d8, None),
        (INF, 0.3, None),  # 9: stop
        (4.099, 2.05, (1.497, 81.54)),  # 10
        (-10.634, 0.1, None),
        (4.996, 0.4, (2.0017, 20.64)),
        (3.471, d13, None),
        (-10.082, 1.6, (1.7432, 49.34)),
        (-5.932, d15, None),  # 15
        (INF, 0.3, (1.54771, 62.84)),
        (INF, 0.3, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7724448B2/example-3")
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
    # From surface 15, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[14:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
