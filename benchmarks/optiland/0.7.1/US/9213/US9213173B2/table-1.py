"""US9213173B2/table-1: zoom lens, 14 elements, 82.4 to 156 mm, f/4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d6, d14, d20, d26
    1: (82.4, 4.6, 18.7, 74.07, 5.0, 39.42, 86.574868),
    2: (105.0, 4.6, 14.7, 42.79, 11.98, 32.45, 93.542918),
    3: (156.0, 4.6, 10.0, 7.08, 27.26, 17.16, 108.849105),
}


def rows(d6, d14, d20, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (97.459, 2.5, (1.72916, 54.7)),  # 1
        (45.551, 9.77, None),
        (-397.295, 2.5, (1.62041, 60.3)),
        (183.591, 1.0, None),
        (59.958, 5.88, (1.80518, 25.4)),  # 5
        (93.562, d6, None),
        (-1631.149, 6.0, (1.8042, 46.5)),
        (-53.043, 2.0, (1.80518, 25.5)),
        (-126.748, 0.1, None),
        (67.633, 4.1, (1.72916, 54.7)),  # 10
        (218.797, 3.04, None),
        (70.331, 2.0, (1.51742, 52.4)),
        (21.848, 11.3, (1.497, 81.6)),
        (74.206, d14, None),
        (INF, 2.4, None),  # 15: stop
        (-91.789, 4.4, (1.8061, 40.9)),
        (-41.761, 2.0, (1.60311, 60.7)),
        (58.975, 1.5, None),
        (58.201, 4.0, (1.69895, 30.1)),
        (85.851, d20, None),  # 20
        (-103.96, 4.7, (1.497, 81.6)),
        (-50.226, 0.1, None),
        (103.369, 6.0, (1.48749, 70.4)),
        (-65.913, 0.8, None),
        (-54.24, 2.0, (1.8044, 39.6)),  # 25
        (-154.466, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9213173B2/table-1")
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
