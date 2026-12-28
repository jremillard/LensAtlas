"""US11073741B2/example-2: zoom lens, 16 elements, 16.48 to 33.95 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d8, d13, d14, d17, d21, d30
    1: (16.48, 2.91, 52.7, 21.05, 6.87, 16.01, 1.6, 7.22, 14.79),
    2: (25.0, 2.91, 40.87, 6.62, 9.0, 6.25, 9.09, 1.51, 23.49),
    3: (33.95, 2.91, 32.51, 1.5, 6.34, 1.65, 12.93, -1.05, 32.8),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 7.78177e-06, -1.16227e-08, 3.61332e-11, -8.46807e-14, 1.32014e-16, -1.19838e-19, 4.73739e-23),
    2: (-0.992823, 7.69669e-07, -2.26384e-08, -9.85352e-11, 6.27986e-13, -2.83991e-15, 3.85776e-18, 0.0),
    3: (0.0, -6.64637e-06, -1.30881e-07, 1.16505e-09, -3.85853e-12, 6.7094e-15, -6.86586e-18, 3.70998e-21),
    4: (0.0, 8.70231e-06, -1.20128e-07, 1.60621e-09, -6.68148e-12, 1.72715e-14, -1.99239e-17, 0.0),
    27: (0.0, -8.02584e-05, 3.37144e-07, -1.26027e-09, 4.18861e-12, -7.10161e-15, 6.02476e-18, -2.38812e-20),
    28: (0.0, -5.78382e-05, 3.44019e-07, -1.08923e-09, 2.82965e-12, -3.79229e-15, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d13, d14, d17, d21, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (3000.0, 2.85, (1.58313, 59.4)),  # 1
        (16.094, 9.83, None),
        (-3000.0, 2.25, (1.854, 40.4)),
        (94.78, 5.52, None),
        (-48.479, 1.22, (1.59522, 67.7)),  # 5
        (88.437, 0.15, None),
        (45.716, 4.61, (1.84666, 23.9)),
        (-800.0, d8, None),
        (67.202, 2.8, (1.85478, 24.8)),
        (-321.896, 0.15, None),  # 10
        (55.662, 1.04, (1.92286, 20.9)),
        (23.425, 5.12, (1.53172, 48.8)),
        (545.072, d13, None),
        (INF, d14, None),  # 14: stop
        (27.357, 1.25, (2.00069, 25.5)),  # 15
        (19.481, 8.91, (1.53775, 74.7)),
        (-90.471, d17, None),
        (-76.37, 4.8, (1.92286, 20.9)),
        (-22.599, 0.97, (1.834, 37.2)),
        (128.497, 3.55, None),  # 20
        (INF, d21, None),
        (29.814, 10.71, (1.497, 81.6)),
        (-51.511, 0.15, None),
        (43.147, 10.29, (1.497, 81.6)),
        (-28.537, 1.23, (2.0509, 26.9)),  # 25
        (264.65, 4.92, None),
        (-58.899, 1.9, (1.854, 40.4)),
        (-481.984, 0.15, None),
        (196.609, 3.51, (1.92286, 20.9)),
        (-143.123, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11073741B2/example-2")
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
