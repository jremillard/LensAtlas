"""US12259534B2/example-4: zoom lens, 13 elements, 56.85 to 242.93 mm, f/4.5 to 7.1. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d3, d8, d11, d14, d19, d23
    1: (56.85, 4.5, 13.51, 2.12, 23.94, 2.63, 10.39, 25.27, 21.47),
    2: (153.09, 6.8, 5.1, 54.79, 16.78, 8.76, 4.26, 11.2, 42.7),
    3: (242.93, 7.1, 3.22, 67.15, 1.93, 11.13, 1.89, 1.92, 66.84),
}


def rows(d3, d8, d11, d14, d19, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (63.487, 1.7, (1.95375, 32.3)),  # 1
        (46.145, 5.5, (1.497, 81.5)),
        (-412.764, d3, None),
        (-291.337, 1.0, (1.51742, 52.4)),
        (20.318, 5.63, (1.673, 38.3)),  # 5
        (-59.893, 0.74, None),
        (-52.272, 1.0, (1.7725, 49.6)),
        (44.08, d8, None),
        (29.952, 3.28, (1.497, 81.5)),
        (-171.152, 0.5, None),  # 10
        (INF, d11, None),  # 11: stop
        (-28.71, 0.8, (1.703, 52.4)),
        (34.075, 2.0, (1.673, 38.3)),
        (134.433, d14, None),
        (141.263, 1.2, (2.0509, 26.9)),  # 15
        (39.129, 4.11, (1.497, 81.5)),
        (-28.244, 0.33, None),
        (44.211, 3.21, (1.65844, 50.9)),
        (-78.835, d19, None),
        (-143.738, 2.45, (1.7888, 28.4)),  # 20
        (-35.836, 3.43, None),
        (-28.098, 1.0, (1.755, 52.3)),
        (44.815, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12259534B2/example-4")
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
