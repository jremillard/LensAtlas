"""US8212913B2/table-23: zoom lens, 11 elements, 4.719 to 83.398 mm, f/2.92 to 5.25. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d17, d20, d22
    1: (4.7193, 2.91879, 38.7672, 0.6, 29.9112, 6.5299, 5.5994, 0.880764),
    2: (33.0029, 3.39129, None, 24.8701, 3.5832, 4.6973, 11.898, 0.871296),
    3: (83.3978, 5.24705, None, 29.9169, 2.4032, 24.8633, 3.0057, 0.849736),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -2.51875e-05, -1.14035e-06, 2.47341e-08, -5.29502e-10),
    15: (0.0, -3.0212e-04, -3.20089e-06, -2.99024e-07, 5.70906e-09),
    18: (0.0, -2.32652e-05, 1.21758e-06, -1.61391e-08, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d20, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (48.02764, 0.3, (1.84666, 23.8)),  # 1
        (30.28906, 4.3495, (1.497, 81.6)),
        (926.55115, 0.15, None),
        (27.23869, 2.932, (1.75057, 48.8)),
        (60.38189, d5, None),  # 5
        (31.30607, 0.7, (2.08, 30.4)),
        (7.50435, 4.4651, None),
        (-19.17689, 0.3005, (1.6894, 40.4)),
        (17.63798, 0.7407, None),
        (17.62356, 1.6377, (1.94595, 18)),  # 10
        (-93.47757, d11, None),
        (INF, 1.2, None),  # 12: stop
        (8.63828, 2.201, (1.6921, 55.6)),
        (169.54109, 2.1055, None),
        (10.35891, 1.8904, (1.66924, 56.9)),  # 15
        (-8.02287, 0.3885, (1.73281, 34.1)),
        (6.70746, d17, None),
        (13.99824, 2.5, (1.5882, 59)),
        (-15.33828, 0.3, (1.847, 23.8)),
        (-31.91402, d20, None),  # 20
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8212913B2/table-23")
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
