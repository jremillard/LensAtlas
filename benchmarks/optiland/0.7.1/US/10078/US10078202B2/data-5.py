"""US10078202B2/data-5: zoom lens, 18 elements, 72.1 to 193.96 mm, f/4.58 to 5.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d3, d8, d14, d17, d24, d32
    1: (72.1, 4.58, 16.7, 2.0, 29.24, 2.41, 11.59, 4.7, 46.09),
    2: (129.94, 5.51, 9.45, 15.23, 11.55, 9.49, 6.36, 2.88, 63.74),
    3: (193.96, 5.86, 6.36, 26.28, 1.2, 16.46, 2.0, 1.03, 73.33),
}


def rows(d3, d8, d14, d17, d24, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (66.176, 1.25, (1.8, 29.8)),  # 1
        (40.055, 6.0, (1.59522, 67.7)),
        (-778.361, d3, None),
        (67.768, 1.05, (1.7725, 49.6)),
        (30.919, 4.16, None),  # 5
        (-71.75, 1.05, (1.58913, 61.1)),
        (34.394, 4.89, (1.80518, 25.4)),
        (147.698, d8, None),
        (58.6, 3.55, (1.60311, 60.6)),
        (-295.263, 0.15, None),  # 10
        (40.085, 5.47, (1.48749, 70.2)),
        (-54.974, 1.05, (1.90366, 31.3)),
        (-269.455, 0.71, None),
        (INF, d14, None),  # 14: stop
        (-45.707, 0.9, (1.66998, 39.3)),  # 15
        (21.6, 6.01, (1.8, 29.8)),
        (83.097, d17, None),
        (-404.679, 3.52, (1.804, 46.6)),
        (-38.78, 0.15, None),
        (86.512, 7.85, (1.60311, 60.6)),  # 20
        (-23.22, 0.95, (1.90366, 31.3)),
        (-171.263, 0.15, None),
        (45.851, 2.66, (1.7725, 49.6)),
        (943.105, d24, None),
        (214.108, 0.95, (1.883, 40.8)),  # 25
        (30.18, 2.76, None),
        (-46.195, 5.09, (1.84666, 23.9)),
        (-27.28, 7.99, None),
        (-24.126, 1.05, (1.70154, 41.2)),
        (-156.084, 0.15, None),  # 30
        (50.204, 2.27, (1.84666, 23.9)),
        (98.403, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10078202B2/data-5")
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
