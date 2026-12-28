"""US8223440B2/embodiment-2: zoom lens, 24 elements, 8.2 to 164 mm, f/1.8 to 2.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 27

POSITIONS = {  # focal length, F-number, half field, d14, d23, d26
    1: (8.2, 1.8, 33.85, 0.53, 56.24, 4.4),
    2: (16.4, 1.8, 18.54, 22.2, 31.47, 7.5),
    3: (33.29, 1.8, 9.38, 36.98, 14.23, 9.97),
    4: (109.33, 1.87, 2.88, 51.19, 3.29, 6.69),
    5: (164.0, 2.73, 1.92, 53.78, 5.68, 1.71),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    15: (8.5886, -4.50041e-07, 7.05382e-06, 1.66019e-08, -1.80303e-08, -8.87373e-10, 7.49637e-11, 1.9934e-11, -8.01854e-13, -1.17115e-13, 5.80206e-15),
}  # fmt: skip


def rows(d14, d23, d26):
    """Surfaces 1 to 47: radius, thickness, (index, Abbe number)."""
    return [
        (-321.282, 1.8, (1.8, 29.8)),  # 1
        (155.978, 0.27, None),
        (148.778, 5.0, (1.43387, 95.1)),
        (939.166, 1.64, None),
        (7215.908, 1.8, (1.8, 29.8)),  # 5
        (142.263, 1.56, None),
        (181.56, 11.04, (1.43387, 95.1)),
        (-127.642, 10.88, None),
        (-2147.703, 4.17, (1.43387, 95.1)),
        (-253.41, 0.15, None),  # 10
        (146.659, 8.29, (1.5924, 68.3)),
        (-222.853, 0.15, None),
        (59.292, 7.7, (1.7725, 49.6)),
        (152.159, d14, None),
        (228.519, 0.7, (1.883, 40.8)),  # 15
        (16.263, 5.43, None),
        (-10264.248, 6.59, (1.80518, 25.4)),
        (-15.549, 0.7, (1.755, 52.3)),
        (25.59, 0.68, None),
        (20.925, 5.61, (1.60342, 38)),  # 20
        (-53.448, 1.38, None),
        (-24.853, 0.7, (1.83481, 42.7)),
        (-134.693, d23, None),
        (-28.312, 0.7, (1.7432, 49.3)),
        (46.74, 2.8, (1.84666, 23.8)),  # 25
        (-2634.956, d26, None),
        (INF, 1.3, None),  # 27: stop
        (394.928, 5.18, (1.65844, 50.9)),
        (-33.348, 0.15, None),
        (74.155, 3.2, (1.51823, 58.9)),  # 30
        (3654.252, 0.15, None),
        (83.98, 7.0, (1.51633, 64.1)),
        (-31.528, 1.5, (1.834, 37.2)),
        (-336.28, 35.2, None),
        (38.818, 6.68, (1.48749, 70.2)),  # 35
        (-49.746, 1.67, None),
        (-75.132, 1.8, (1.83481, 42.7)),
        (27.229, 6.15, (1.51742, 52.4)),
        (-399.526, 2.67, None),
        (180.001, 6.83, (1.48749, 70.2)),  # 40
        (-24.173, 1.8, (1.834, 37.2)),
        (-51.301, 0.18, None),
        (58.679, 4.8, (1.51633, 64.1)),
        (-104.601, 4.5, None),
        (INF, 30.0, (1.60342, 38)),  # 45
        (INF, 16.2, (1.51633, 64.2)),
        (INF, 7.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8223440B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 44, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[43:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
