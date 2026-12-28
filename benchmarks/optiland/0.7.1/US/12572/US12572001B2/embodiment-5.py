"""US12572001B2/embodiment-5: zoom lens, 12 elements, 15.53 to 29.15 mm, f/4.6 to 5.59. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d8, d17, d19, d21, d23
    1: (15.53, 4.6, 49.2, 32.68, 4.32, 10.14, 2.4, 15.7),
    2: (20.47, 5.01, 43.44, 17.17, 4.5, 6.17, 2.92, 23.59),
    3: (29.15, 5.59, 35.66, 1.2, 5.63, 3.93, 9.77, 24.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, 7.78121e-06, -1.41841e-07, 1.32693e-09, -7.58503e-12),
    21: (0.0, 4.9377e-05, -4.36212e-08, 1.50692e-09, -6.87281e-12),
}  # fmt: skip


def rows(d8, d17, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (50.254, 1.8, (2.0509, 26.9)),  # 1
        (19.398, 6.82, None),
        (135.195, 1.4, (1.95375, 32.3)),
        (30.089, 5.41, None),
        (-47.967, 1.3, (1.497, 81.5)),  # 5
        (37.077, 0.19, None),
        (35.891, 7.61, (1.82283, 30.8)),
        (-62.958, d8, None),
        (100.0, 1.0, (1.53458, 47.9)),
        (20.0, 2.47, (1.84733, 42.8)),  # 10
        (-7293.532, 3.2, None),
        (INF, 6.7, None),  # 12: stop
        (20.31, 3.45, (1.56657, 68.8)),
        (-23.439, 0.77, None),
        (-17.148, 1.0, (1.90043, 37.4)),  # 15
        (58.384, 4.41, (1.497, 81.5)),
        (-15.093, d17, None),
        (-22.042, 1.1, (1.85, 35)),
        (-73.968, d19, None),
        (123.352, 4.61, (1.5138, 54.6)),  # 20
        (-32.035, d21, None),
        (-43.536, 1.5, (1.88449, 39)),
        (-87.118, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12572001B2/embodiment-5")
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
