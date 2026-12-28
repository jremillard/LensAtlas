"""US8456746B2/example-3: zoom lens, 23 elements, 8.2 to 164 mm, f/1.8 to 2.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d11, d20, d23
    1: (8.2, 1.8, 33.85, 1.01, 55.23, 4.4),
    2: (164.0, 2.66, 1.92, 53.39, 5.98, 1.28),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    12: (8.5886, -4.50041e-07, 7.05382e-06, 1.66019e-08, -1.80303e-08, -8.87373e-10, 7.49637e-11, 1.9934e-11, -8.01854e-13, -1.17115e-13, 5.80206e-15),
}  # fmt: skip


def rows(d11, d20, d23):
    """Surfaces 1 to 44: radius, thickness, (index, Abbe number)."""
    return [
        (-250.166, 1.8, (1.7495, 35.3)),  # 1
        (260.314, 4.05, None),
        (634.876, 1.8, (1.80518, 25.4)),
        (115.683, 16.59, (1.603, 65.4)),
        (-165.307, 7.57, None),  # 5
        (135.131, 7.29, (1.497, 81.5)),
        (-3076.056, 0.15, None),
        (103.281, 6.83, (1.603, 65.4)),
        (634.581, 0.15, None),
        (71.073, 5.64, (1.7725, 49.6)),  # 10
        (158.452, d11, None),
        (228.519, 0.7, (1.883, 40.8)),
        (16.094, 5.93, None),
        (-123.223, 6.59, (1.80518, 25.4)),
        (-15.129, 0.7, (1.755, 52.3)),  # 15
        (30.692, 0.68, None),
        (23.413, 5.61, (1.60342, 38)),
        (-39.635, 0.88, None),
        (-24.853, 0.7, (1.83481, 42.7)),
        (-134.691, d20, None),  # 20
        (-28.312, 0.7, (1.7432, 49.3)),
        (46.74, 2.8, (1.84666, 23.8)),
        (-2634.956, d23, None),
        (INF, 1.3, None),  # 24: stop
        (260.557, 5.08, (1.65844, 50.9)),  # 25
        (-47.039, 0.15, None),
        (2625.907, 6.19, (1.51633, 64.1)),
        (-26.855, 1.8, (1.834, 37.2)),
        (-52.511, 0.15, None),
        (227.831, 2.84, (1.51633, 64.1)),  # 30
        (-207.054, 35.2, None),
        (31.737, 7.87, (1.51633, 64.1)),
        (-79.357, 0.5, None),
        (-126.943, 1.8, (1.883, 40.8)),
        (26.148, 8.93, (1.51742, 52.4)),  # 35
        (-59.29, 0.15, None),
        (63.752, 6.37, (1.48749, 70.2)),
        (-32.186, 1.8, (1.883, 40.8)),
        (886.761, 0.15, None),
        (51.628, 3.76, (1.51823, 58.9)),  # 40
        (-144.464, 4.5, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.2)),
        (INF, 7.65, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8456746B2/example-3")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
