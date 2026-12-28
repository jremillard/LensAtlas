"""US10310241B2/table-13: zoom lens, 15 elements, 123.7 to 290.532 mm, f/4.6 to 6.03. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d15, d23, d27
    1: (123.7, 4.6, 6.5, 8.87, 18.93, 27.91, 37.600536),
    2: (199.066, 5.1, 4.0, 51.24, 7.36, 13.25, 59.675183),
    3: (290.532, 6.03, 2.8, 68.92, 6.82, 2.5, 90.719435),
}


def rows(d5, d15, d23, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (70.162, 6.719, (1.48749, 70.24)),  # 1
        (1062.964, 0.15, None),
        (72.242, 1.7, (1.79952, 42.22)),
        (40.808, 7.95, (1.497, 81.55)),
        (95.931, d5, None),  # 5
        (-99.283, 1.1, (1.65412, 39.68)),
        (46.676, 3.671, (1.84666, 23.78)),
        (-227.495, 1.85, None),
        (-45.478, 1.1, (1.744, 44.79)),
        (-130.368, 4.24, None),  # 10
        (1010.844, 3.02, (1.6968, 55.53)),
        (-57.629, 0.2, None),
        (47.198, 4.388, (1.58913, 61.13)),
        (-554.056, 1.12, (1.90366, 31.31)),
        (39.442, d15, None),  # 15
        (INF, 9.97, None),  # 16: stop
        (1476.75, 2.844, (1.497, 81.55)),
        (-113.772, 1.0, None),
        (2490.306, 5.6, (1.58913, 61.13)),
        (-27.109, 1.0, (1.7495, 35.33)),  # 20
        (-601.561, 0.5, None),
        (149.878, 3.977, (1.8044, 39.58)),
        (-66.211, d23, None),
        (-65.9, 1.84, (1.80518, 25.43)),
        (-34.671, 1.16, None),  # 25
        (-33.551, 0.8, (1.618, 63.33)),
        (52.978, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10310241B2/table-13")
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
