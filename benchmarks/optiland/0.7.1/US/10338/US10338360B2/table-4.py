"""US10338360B2/table-4: zoom lens, 14 elements, 56.498 to 289.884 mm, f/4.5 to 6.27. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d10, d22, d26
    1: (56.498, 4.5, 14.5, 13.914, 34.066, 3.01, 51.990243),
    2: (99.947, 4.79, 8.0, 50.109, 19.088, 6.188, 52.270307),
    3: (289.884, 6.27, 2.8, 93.695, 3.0, 4.549, 76.267013),
}


def rows(d5, d10, d22, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (65.353, 5.94, (1.51633, 64.14)),  # 1
        (591.562, 0.15, None),
        (103.075, 1.7, (1.7859, 44.2)),
        (41.348, 8.27, (1.48749, 70.24)),
        (211.702, d5, None),  # 5
        (-241.38, 1.2, (1.7859, 44.2)),
        (17.988, 2.96, (1.84666, 23.78)),
        (88.074, 2.101, None),
        (-51.768, 1.1, (1.91082, 35.25)),
        (183.198, d10, None),  # 10
        (160.717, 3.22, (1.72916, 54.68)),
        (-90.648, 0.2, None),
        (26.431, 4.92, (1.497, 81.55)),
        (-41.142, 1.2, (1.8061, 33.27)),
        (313.76, 2.7, None),  # 15
        (INF, 8.933, None),  # 16: stop
        (62.054, 1.1, (1.8061, 33.27)),
        (25.205, 1.242, None),
        (109.122, 4.54, (1.58913, 61.13)),
        (-57.553, 0.2, None),  # 20
        (24.527, 3.73, (1.58313, 59.37)),
        (-231.862, d22, None),
        (-100.601, 2.11, (1.84666, 23.78)),
        (-36.003, 1.952, None),
        (-32.813, 1.0, (1.755, 52.32)),  # 25
        (33.533, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10338360B2/table-4")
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
