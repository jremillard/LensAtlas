"""US9019621B2/data-5: zoom lens, 10 elements, 0.94 to 1.22 mm, f/5.4 to 5.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d4, d6, d11, d15, d24
    1: (0.94, 5.4, 71.355, 0.53, 0.4, 0.15, 1.74, -0.069117),
    2: (1.09, 5.57, 50.85, 0.53, 0.4, 0.91, 0.98, -0.282023),
    3: (1.23, 5.4, 38.285, 0.53, 0.4, 1.73, 0.16, -0.625477),
    4: (1.22, 5.35, 38.1, 0.5, 0.43, 1.73, 0.16, -0.662798),
}


def rows(d4, d6, d11, d15, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 0.36, (1.883, 40.76)),  # 1
        (1.102, 0.82, None),
        (INF, 0.31, (1.514, 74)),
        (INF, d4, None),
        (8.21, 0.6, (1.51742, 52.43)),  # 5
        (2.334, d6, None),
        (6.426, 1.0, (1.51633, 64.14)),
        (-3.085, 0.25, None),
        (99.199, 0.9, (1.7725, 49.6)),
        (-2.013, 0.31, (1.92286, 18.9)),  # 10
        (-3.076, d11, None),
        (INF, 0.03, None),  # 12: stop
        (INF, 0.28, (1.48749, 70.23)),
        (1.1, 0.32, (1.5927, 35.31)),
        (1.743, d15, None),  # 15
        (2.558, 1.45, (1.48749, 70.23)),
        (-16.397, 0.16, None),
        (2.293, 1.47, (1.48749, 70.23)),
        (-2.029, 0.4, (1.92286, 18.9)),
        (-10.233, 0.15, None),  # 20
        (INF, 0.4, (1.523, 58.5)),
        (INF, 0.5, None),
        (INF, 1.6, (1.51633, 64.14)),
        (INF, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9019621B2/data-5")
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
