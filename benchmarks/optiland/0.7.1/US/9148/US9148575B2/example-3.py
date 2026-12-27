"""US9148575B2/example-3: zoom lens, 8 elements, 2.25 to 9.08 mm, f/1.46 to 2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d16, d18
    1: (2.25, 1.46, 41.3, 13.17, 0.51, 1.402926),
    2: (4.78, 1.94, None, 4.37, 3.17, 1.404376),
    3: (9.08, 2.8, None, 0.66, 7.7, 1.398011),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -3.1572e-03, -8.90259e-05, 1.50592e-06, 4.75512e-07),
    14: (0.0, 1.11284e-03, -9.90132e-05, 1.07057e-05, 4.75512e-07),
}  # fmt: skip


def rows(d6, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (9.957, 0.45, (1.883, 40.8)),  # 1
        (4.038, 2.63, None),
        (-9.237, 0.45, (1.6779, 50.7)),
        (27.184, 0.15, None),
        (10.952, 0.93, (1.95906, 17.5)),  # 5
        (39.88, d6, None),
        (INF, 0.15, None),  # 7: stop
        (6.826, 1.68, (1.59522, 67.7)),
        (32.839, 0.15, None),
        (5.165, 2.62, (1.497, 81.5)),  # 10
        (-8.958, 0.4, (1.90366, 31.3)),
        (13.917, 0.72, None),
        (6.015, 2.6, (1.5311, 56)),
        (-6.094, 1.6, None),
        (-7.324, 0.5, (1.69895, 30.1)),  # 15
        (-36.247, d16, None),
        (INF, 0.6, (1.51633, 64.1)),
        (INF, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9148575B2/example-3")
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
