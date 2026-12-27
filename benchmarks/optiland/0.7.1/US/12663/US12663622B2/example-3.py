"""US12663622B2/example-3: zoom lens, 18 elements, 16.646 to 33.748 mm, f/4.52 to 6.66. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d21, d25, d29
    1: (16.6464, 4.52204, 53.3567, 21.0889, 2.6476, 8.3011, 13.4),
    2: (23.7126, 5.41018, None, 10.0595, 2.1578, 9.9207, 21.064),
    3: (33.7484, 6.65977, None, 2.1989, 1.817, 10.04, 33.9549),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.362278, -1.03419e-05, -4.28353e-08, 1.31865e-09, -1.51096e-11, 6.52429e-14, -1.02684e-16),
    4: (-0.950528, 2.61201e-05, -3.58785e-07, 1.20063e-08, -1.65948e-10, 9.98254e-13, -2.26681e-15),
    18: (0.0, -6.96842e-05, -2.72178e-09, 2.72327e-09, 2.23474e-11, 0.0, 0.0),
    19: (0.0, 1.77423e-06, -8.19141e-08, -3.97632e-09, 4.81693e-11, -3.57031e-13, 0.0),
}  # fmt: skip


def rows(d8, d21, d25, d29):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (51.2783, 1.5, (1.8042, 46.5)),  # 1
        (17.1612, 3.9751, None),
        (22.5736, 3.4, (1.5338, 55.6)),
        (10.6408, 8.6783, None),
        (-58.711, 1.2, (1.59283, 68.6)),  # 5
        (42.335, 0.3191, None),
        (27.7119, 4.1959, (1.6796, 31.6)),
        (-70.1409, d8, None),
        (INF, 1.4, None),  # 9: stop
        (15.5563, 1.5, (1.77687, 49.5)),  # 10
        (7.4383, 0.01, (1.56732, 42.8)),
        (7.4383, 4.9493, (1.69977, 40.7)),
        (-24.233, 0.842, None),
        (-17.4116, 0.6, (2.001, 29.1)),
        (14.8239, 0.01, (1.56732, 42.8)),  # 15
        (14.8239, 2.9727, (1.497, 81.6)),
        (-48.5478, 0.2, None),
        (75.2259, 6.5088, (1.55332, 71.7)),
        (-13.2281, 0.2, None),
        (330.8196, 1.97, (1.79808, 21.6)),  # 20
        (-43.8064, d21, None),
        (249.3646, 3.9936, (1.94595, 18)),
        (-22.3314, 0.01, (1.56732, 42.8)),
        (-22.3314, 0.6, (1.92119, 24)),
        (22.6618, d25, None),  # 25
        (-65.5935, 8.2174, (1.59283, 68.6)),
        (-13.6778, 0.01, (1.56732, 42.8)),
        (-13.6778, 1.2, (1.82937, 39.4)),
        (-40.5058, d29, None),
        (INF, 2.1, (1.5168, 64.2)),  # 30
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12663622B2/example-3")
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
