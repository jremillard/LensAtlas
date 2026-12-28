"""US9897788B2/example-1: zoom lens, 14 elements, 12.4 to 12.49 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d2, d4, d6, d12, d18, d28
    1: (12.4, 4.12, 60.18, 11.98, 19.0, 4.48, 22.94, 3.23, 38.39),
    2: (16.79, 4.12, 52.18, 11.98, 19.0, 4.48, 9.09, 2.59, 47.46),
    3: (21.5, 4.12, 45.18, 11.98, 19.0, 4.48, 0.5, 2.52, 57.21),
    4: (12.49, 4.12, 59.99, 17.52, 5.46, 12.48, 22.94, 3.23, 38.39),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (-0.811999, -5.33236e-06, -1.54255e-08, 5.34143e-11, -9.97157e-14, 9.05261e-17, -3.32091e-20),
    6: (0.254156, 7.12178e-06, -1.59282e-08, 1.62261e-11, -2.78597e-15, -1.52035e-17, 0.0),
    26: (9.02795, 2.22817e-05, 3.81811e-08, 8.05195e-09, -1.05e-10, 8.79476e-13, 0.0),
}  # fmt: skip


def rows(d2, d4, d6, d12, d18, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (61.454, 2.5, (1.883, 40.8)),  # 1
        (30.651, d2, None),
        (40.238, 2.0, (1.76385, 48.5)),
        (22.503, d4, None),
        (40.816, 2.5, (1.883, 40.8)),  # 5
        (33.127, d6, None),
        (51.038, 1.5, (1.497, 81.5)),
        (17.217, 8.71, None),
        (-44.249, 1.5, (1.497, 81.5)),
        (36.231, 0.5, None),  # 10
        (31.834, 4.95, (1.834, 37.2)),
        (-181.295, d12, None),
        (INF, 0.0, None),
        (21.63, 1.0, (1.84666, 23.9)),
        (14.145, 5.64, (1.6134, 44.3)),  # 15
        (-34.977, 1.8, None),
        (-28.664, 1.0, (1.7725, 49.6)),
        (182.134, d18, None),
        (INF, 5.63, None),  # 19: stop
        (37.342, 1.0, (1.91082, 35.3)),  # 20
        (10.591, 6.27, (1.72825, 28.5)),
        (101.844, 1.0, None),
        (INF, 0.5, None),
        (19.607, 7.7, (1.497, 81.5)),
        (-19.134, 0.5, None),  # 25
        (-31.474, 1.0, (1.834, 37.2)),
        (15.685, 5.92, (1.497, 81.5)),
        (-26.032, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9897788B2/example-1")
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
