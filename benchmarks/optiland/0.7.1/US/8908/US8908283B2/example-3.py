"""US8908283B2/example-3: zoom lens, 10 elements, 29 to 91.7 mm, f/4.1 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d7, d16, d18
    1: (29.0, 4.1, 38.3, 42.02, 2.37, 38.912561),
    2: (50.0, 4.5, None, 18.05, 6.72, 51.279766),
    3: (91.7, 5.8, None, 2.89, 15.04, 75.043758),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (-3.442, -4.018e-07, 7.7512e-09, -2.3967e-10, 1.025e-12, -1.955e-15),
}  # fmt: skip


def rows(d7, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (44.7484, 1.8, (1.883, 40.8)),  # 1
        (19.007, 8.5, None),
        (81.861, 1.6, (1.7725, 49.6)),
        (52.8, 0.2, (1.55389, 38.1)),
        (43.1816, 2.75, None),  # 5
        (29.7977, 3.5, (1.94595, 18)),
        (41.6291, d7, None),
        (27.9527, 5.7, (1.62041, 60.3)),
        (-57.7149, 1.0, (1.801, 35)),
        (-526.6817, 1.5, None),  # 10
        (INF, 1.0, None),  # 11: stop
        (20.937, 6.75, (1.6516, 58.5)),
        (-36.7727, 5.0, (1.834, 37.2)),
        (14.8195, 1.5, None),
        (27.457, 4.0, (1.58144, 40.8)),  # 15
        (-68.0982, d16, None),
        (-83.5171, 1.0, (1.5168, 64.1)),
        (-237.5589, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8908283B2/example-3")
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
