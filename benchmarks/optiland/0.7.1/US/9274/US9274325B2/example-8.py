"""US9274325B2/example-8: zoom lens, 17 elements, 56.6 to 195 mm, f/4.5 to 6.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d23, d26, d29
    1: (56.6, 4.5, 13.57, 1.56, 20.96, 2.0, 6.98, 21.29),
    2: (136.0, 5.93, 5.74, 26.82, 6.73, 2.98, 12.2, 29.32),
    3: (195.0, 6.45, 4.01, 35.74, 0.8, 2.1, 12.35, 35.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    17: (0.0, -7.25041e-06, 7.89743e-07, 1.06878e-08, -2.39056e-10, 1.46728e-12),
    18: (0.0, 1.09767e-04, 1.3992e-06, 5.51587e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d10, d23, d26, d29):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (50.649, 3.0, (1.48749, 70.2)),  # 1
        (161.693, 0.2, None),
        (73.065, 1.5, (1.8061, 40.9)),
        (33.142, 5.2, (1.48749, 70.2)),
        (-238.77, d5, None),  # 5
        (-84.105, 0.9, (1.72, 50.2)),
        (17.89, 2.7, (1.84666, 23.9)),
        (51.604, 1.57, None),
        (-57.183, 0.9, (1.883, 40.8)),
        (198.37, d10, None),  # 10
        (21.412, 3.6, (1.66672, 48.3)),
        (-376.397, 1.9, None),
        (16.155, 5.0, (1.497, 81.5)),
        (-94.067, 0.9, (1.84666, 23.9)),
        (27.936, 2.9, None),  # 15
        (INF, 3.1, None),  # 16: stop
        (126.105, 2.2, (1.58313, 59.4)),
        (5000.0, 3.5, None),
        (-66.878, 1.5, (1.8061, 33.3)),
        (-18.09, 0.6, (1.6935, 53.2)),  # 20
        (24.983, 3.04, None),
        (17.878, 2.8, (1.48749, 70.2)),
        (-31.416, d23, None),
        (3100.554, 0.6, (1.6968, 55.5)),
        (11.657, 2.0, (1.54072, 47.2)),  # 25
        (33.94, d26, None),
        (-34.985, 3.3, (1.762, 40.1)),
        (-14.261, 1.0, (1.51633, 64.1)),
        (-188.963, d29, None),
        (INF, 0.5, (1.51633, 64.1)),  # 30
        (INF, 2.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9274325B2/example-8")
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
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
