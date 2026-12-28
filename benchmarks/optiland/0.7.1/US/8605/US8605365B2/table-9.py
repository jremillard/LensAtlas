"""US8605365B2/table-9: zoom lens, 8 elements, 2.69 to 7.8 mm, f/1.34 to 2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d7, d8, d17
    1: (2.69, 1.34, 65.3, 12.132, 9.614, 5.96175),
    2: (7.8, 2.42, 21.9, 1.909, 1.582, 13.993831),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -5.863e-05, 1.065e-06, 8.561e-08),
    12: (0.0, 5.909e-04, 2.565e-06, 2.859e-07),
}  # fmt: skip


def rows(d7, d8, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (23.799, 1.0, (1.804, 46.6)),  # 1
        (9.066, 3.02, None),
        (16.832, 0.99, (1.7725, 49.6)),
        (6.954, 4.97, None),
        (-17.319, 0.8, (1.51742, 52.4)),  # 5
        (10.634, 2.71, (1.84666, 23.8)),
        (79.205, d7, None),
        (INF, d8, None),  # 8: stop
        (9.476, 2.05, (1.618, 63.4)),
        (14.942, 0.1, None),  # 10
        (9.355, 4.19, (1.58636, 60.9)),
        (-88.878, 0.5, None),
        (31.041, 0.8, (1.84666, 23.8)),
        (6.681, 4.46, (1.51823, 59)),
        (-13.041, 1.0, None),  # 15
        (INF, 2.0, (1.51633, 64.1)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8605365B2/table-9")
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
