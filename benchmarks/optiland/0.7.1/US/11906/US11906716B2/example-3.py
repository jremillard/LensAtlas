"""US11906716B2/example-3: zoom lens, 17 elements, 24.8 to 82.5 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d18, d21, d25, d27, d33
    1: (24.8, 2.92, 42.56, 2.0, 25.662, 9.597, 6.192, 2.0, 4.901, 11.755208),
    2: (50.0, 2.92, None, 21.323, 7.746, 5.312, 11.864, 3.105, 4.716, 21.929193),
    3: (82.5, 2.92, None, 36.906, 2.0, 1.5, 21.415, 2.0, 2.0, 30.775295),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 4.25283e-06, -2.28156e-09, -7.12258e-14, 7.16065e-15),
    15: (0.0, -3.75837e-06, 9.56813e-10, -1.31531e-12, 1.97978e-16),
    27: (0.0, 1.09037e-05, -5.09501e-11, -1.76649e-12, 1.58609e-14),
    32: (0.0, 1.01091e-05, 1.61408e-08, 3.76726e-12, 1.25182e-13),
}  # fmt: skip


def rows(d5, d13, d18, d21, d25, d27, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (454.1335, 2.5, (1.94594, 17.98)),  # 1
        (158.8346, 5.629, (1.816, 46.59)),
        (-1850.8518, 0.2, None),
        (62.5732, 5.149, (1.816, 46.59)),
        (111.4228, d5, None),  # 5
        (143.7538, 2.0, (1.816, 46.59)),
        (20.1321, 9.695, None),
        (-48.3009, 2.346, (1.883, 40.66)),
        (156.4679, 0.2, None),
        (65.6396, 6.565, (1.80518, 25.45)),  # 10
        (-42.2522, 2.354, None),
        (-26.3896, 1.2, (1.6968, 55.52)),
        (-61.8795, d13, None),
        (INF, 1.5, None),  # 14: stop
        (46.9137, 2.985, (1.816, 46.59)),  # 15
        (79.9069, 0.2, None),
        (56.4482, 6.543, (1.49782, 82.57)),
        (-69.0474, d18, None),
        (78.4165, 1.3, (1.90366, 31.27)),
        (26.6178, 9.263, (1.59319, 67.9)),  # 20
        (-58.5857, d21, None),
        (-29.0948, 1.2, (1.801, 34.92)),
        (-53.3089, 2.957, None),
        (64.8393, 6.5, (1.48749, 70.32)),
        (-36.281, d25, None),  # 25
        (-486.6338, 2.667, (1.58887, 61.13)),
        (-77.9833, d27, None),
        (208.942, 1.2, (1.90366, 31.27)),
        (40.1016, 3.903, None),
        (-103.698, 6.199, (1.84666, 23.8)),  # 30
        (-35.7067, 3.104, None),
        (-19.6292, 1.5, (1.816, 46.59)),
        (-40.5502, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11906716B2/example-3")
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
