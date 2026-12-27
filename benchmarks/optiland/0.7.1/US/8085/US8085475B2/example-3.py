"""US8085475B2/example-3: zoom lens, 15 elements, 7.201 to 13.603 mm, f/4.04 to 4.14. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d9, d13, d21, d23, d26
    1: (7.2009, 4.03569, 58.9271, 18.026, 1.7982, 2.4078, 4.9978, 15.382691),
    2: (9.9186, 3.88161, None, 8.4931, 2.1728, 1.7, 11.2027, 15.381073),
    3: (13.603, 4.1387, None, 1.446, 1.671, 1.7108, 18.176, 15.385879),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-0.549068, -1.42254e-05, -1.04715e-07, -1.46986e-10, 3.11013e-12, -2.87242e-14),
    26: (0.0, 8.232e-05, -7.52604e-08, 6.50947e-09, -9.16057e-11, 4.80195e-13),
}  # fmt: skip


def rows(d9, d13, d21, d23, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (30.4478, 2.0, (1.8042, 46.5)),  # 1
        (18.875, 7.3489, None),
        (27.7575, 1.9278, (1.8042, 46.5)),
        (16.4288, 3.2684, None),
        (19.6, 1.55, (1.8047, 41)),  # 5
        (10.8997, 7.7233, None),
        (-225.1144, 1.8931, (1.497, 81.6)),
        (16.3206, 3.9917, (1.8061, 33.3)),
        (57.9991, d9, None),
        (18.8477, 0.7, (1.72342, 38)),  # 10
        (6.2304, 2.3685, (1.684, 31.3)),
        (115.5449, 1.707, None),
        (INF, d13, None),  # 13: stop
        (INF, 0.7, (1.84666, 23.8)),
        (13.7124, 4.7804, (1.51823, 59)),  # 15
        (-15.0169, 1.1369, None),
        (-8.8294, 0.8, (1.5168, 64.2)),
        (104.2775, 3.148, (1.497, 81.6)),
        (-12.2186, 0.2, None),
        (33.4576, 3.2883, (1.497, 81.6)),  # 20
        (-21.1235, d21, None),
        (30.9438, 1.0, (1.58144, 40.9)),
        (19.5296, d23, None),
        (-73.9142, 1.0, (1.80518, 25.5)),
        (123.3443, 3.4137, (1.525, 70.3)),  # 25
        (-19.502, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8085475B2/example-3")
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
