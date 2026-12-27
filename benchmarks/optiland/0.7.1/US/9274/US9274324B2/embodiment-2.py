"""US9274324B2/embodiment-2: zoom lens, 13 elements, 5.976 to 23.901 mm, f/1.44 to 2.28. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d2, d8, d18, d23, d25
    1: (5.9757, 1.44221, 37.2339, 0.5, 19.9474, 4.268, 1.2804, 3.535053),
    2: (11.9349, 1.74828, None, 4.4699, 7.4873, 7.1562, 2.7091, 3.551472),
    3: (23.9013, 2.2775, None, 7.8973, 0.15, 14.6481, 3.2971, 3.519705),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.54026e-05, 3.97336e-07, -2.54627e-09, 4.89705e-12),
    4: (0.0, -2.68846e-05, -8.56347e-08, 1.86289e-10, 1.95052e-10),
    9: (0.54397, -7.61924e-05, -6.53856e-07, 4.24068e-09, -9.15692e-11),
    17: (0.0, -1.91518e-04, -2.76028e-07, 1.96711e-08, 0.0),
    18: (0.0, -7.00488e-05, -4.07578e-07, 1.22831e-08, 1.75685e-10),
    19: (0.0, -5.9384e-05, 5.44141e-07, 0.0, 0.0),
    25: (0.0, -5.63299e-05, -7.13263e-07, 2.06193e-07, -5.49513e-10),
}  # fmt: skip


def rows(d2, d8, d18, d23, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (18.769, 4.567, (1.618, 63.4)),  # 1
        (101.98, d2, None),
        (75.519, 0.75, (1.73417, 52.8)),
        (8.365, 5.339, None),
        (-22.156, 1.0, (1.64347, 60)),  # 5
        (22.714, 0.15, None),
        (18.533, 1.877, (1.99, 19)),
        (48.21, d8, None),
        (13.319, 2.103, (1.93161, 26.3)),
        (421.968, 0.609, None),  # 10
        (11.64, 2.058, (1.71885, 54.4)),
        (166.583, 0.5, (1.97554, 19.2)),
        (9.267, 2.025, None),
        (INF, 0.943, None),  # 14: stop
        (163.986, 1.0, (1.95594, 19.5)),  # 15
        (19.803, 0.854, None),
        (13.299, 2.555, (1.72082, 54.2)),
        (-20.32, d18, None),
        (51.026, 1.122, (1.883, 40.8)),
        (119.387, 0.15, None),  # 20
        (23.094, 0.5, (1.487, 82)),
        (10.718, 1.381, (1.95747, 22.3)),
        (20.511, d23, None),
        (16.24, 0.75, (1.6355, 23.9)),
        (12.702, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9274324B2/embodiment-2")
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
