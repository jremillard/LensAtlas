"""US9019621B2/data-3: zoom lens, 10 elements, 0.95 to 1.17 mm, f/5.41 to 5.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d8, d11, d15, d24
    1: (0.95, 5.41, 71.33, 0.7, 0.35, 0.15, 1.5, -0.071518),
    2: (1.08, 5.53, 53.095, 0.7, 0.35, 0.79, 0.86, -0.269557),
    3: (1.21, 5.4, 41.2, 0.7, 0.35, 1.49, 0.16, -0.569404),
    4: (1.17, 5.26, 41.725, 0.48, 0.57, 1.49, 0.16, -0.697948),
}


def rows(d6, d8, d11, d15, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 0.36, (1.883, 40.76)),  # 1
        (1.219, 0.82, None),
        (INF, 0.31, (1.514, 73.43)),
        (INF, 1.07, None),
        (-3.199, 0.6, (1.51742, 52.43)),  # 5
        (-1.762, d6, None),
        (-1.5, 0.3, (1.51633, 64.14)),
        (-2.732, d8, None),
        (5.195, 0.9, (1.7725, 49.6)),
        (-2.09, 0.31, (1.92286, 18.9)),  # 10
        (-3.497, d11, None),
        (INF, 0.03, None),  # 12: stop
        (INF, 0.28, (1.48749, 70.23)),
        (1.2, 0.32, (1.5927, 35.31)),
        (1.783, d15, None),  # 15
        (2.734, 1.45, (1.48749, 70.23)),
        (44.661, 0.16, None),
        (2.074, 1.47, (1.48749, 70.23)),
        (-1.828, 0.4, (1.92286, 18.9)),
        (-4.725, 0.15, None),  # 20
        (INF, 0.4, (1.523, 58.5)),
        (INF, 0.5, None),
        (INF, 1.6, (1.51633, 64.14)),
        (INF, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9019621B2/data-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
