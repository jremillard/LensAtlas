"""US12645058B2/example-5: zoom lens, 11 elements, 49.71 to 201.95 mm, f/5.1 to 7.24. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d3, d6, d11, d15, d18, d20
    1: (49.71, 5.1, 15.36, 2.0, 20.48, 5.55, 14.9, 9.57, 15.0),
    2: (102.75, 6.27, 7.57, 34.98, 13.79, 3.67, 12.37, 26.57, 9.1),
    3: (201.95, 7.24, 3.87, 59.15, 4.13, 3.68, 6.67, 37.86, 13.16),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, 1.89753e-07, -1.83776e-08, 1.98799e-10, 0.0, 0.0),
    15: (0.0, 4.67419e-05, 1.45817e-07, -7.40629e-09, 2.95336e-10, -3.48988e-12),
}  # fmt: skip


def rows(d3, d6, d11, d15, d18, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (46.46, 1.5, (1.91082, 35.2)),  # 1
        (34.45, 5.15, (1.497, 81.5)),
        (-575.893, d3, None),
        (-55.662, 0.8, (1.7725, 49.6)),
        (15.39, 2.23, (2.0509, 26.9)),  # 5
        (28.747, d6, None),
        (INF, 0.38, None),  # 7: stop
        (19.339, 3.3, (1.48749, 70.2)),
        (-60.917, 2.42, None),
        (-18.996, 1.0, (1.84666, 23.9)),  # 10
        (-30.81, d11, None),
        (40.899, 3.39, (1.497, 81.5)),
        (-20.594, 3.03, None),
        (-20.033, 1.9, (1.5311, 55.9)),
        (-31.946, d15, None),  # 15
        (-61.564, 1.5, (1.89286, 20.4)),
        (-26.333, 0.7, (1.7725, 49.6)),
        (25.922, d18, None),
        (-427.813, 2.34, (1.58419, 69.2)),
        (-51.504, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12645058B2/example-5")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
