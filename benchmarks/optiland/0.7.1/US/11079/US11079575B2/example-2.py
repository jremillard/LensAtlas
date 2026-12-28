"""US11079575B2/example-2: zoom lens, 20 elements, 72 to 194 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d24, d29
    1: (72.0, 2.9, 1.5, 56.701, 24.968, 3.434),
    2: (135.0, 2.9, 37.617, 20.584, 21.322, 7.08),
    3: (194.0, 2.9, 56.701, 1.5, 24.968, 3.434),
}


def rows(d5, d13, d24, d29):
    """Surfaces 1 to 38: radius, thickness, (index, Abbe number)."""
    return [
        (168.091, 2.8, (1.84666, 23.8)),  # 1
        (113.985, 7.6, (1.49782, 82.57)),
        (-1342.958, 0.1, None),
        (105.542, 6.5, (1.49782, 82.57)),
        (756.079, d5, None),  # 5
        (93.277, 1.8, (1.713, 53.96)),
        (35.899, 7.963, None),
        (-123.058, 1.8, (1.51742, 52.2)),
        (88.115, 0.1, None),
        (55.675, 4.15, (1.84666, 23.8)),  # 10
        (239.18, 3.827, None),
        (-60.29, 1.8, (1.51823, 58.82)),
        (-401.012, d13, None),
        (INF, 2.5, None),  # 14: stop
        (125.38, 3.57, (1.83481, 42.73)),  # 15
        (-451.692, 0.1, None),
        (60.877, 4.36, (1.59319, 67.9)),
        (373.299, 0.1, None),
        (40.071, 4.9, (1.49782, 82.57)),
        (128.851, 0.987, None),  # 20
        (370.6, 1.8, (1.68893, 31.16)),
        (32.352, 0.1, None),
        (26.342, 4.24, (1.84666, 23.8)),
        (25.137, d24, None),
        (97.606, 6.18, (1.49782, 82.57)),  # 25
        (-39.284, 2.0, (1.90366, 31.27)),
        (-123.125, 4.984, None),
        (183.032, 3.72, (1.883, 40.66)),
        (-106.025, d29, None),
        (77.498, 3.75, (1.84666, 23.8)),  # 30
        (-155.434, 1.5, (1.90265, 35.72)),
        (37.559, 2.958, None),
        (-5844.463, 1.5, (1.49782, 82.57)),
        (69.608, 5.05, None),
        (5387.656, 2.8, (1.62299, 58.12)),  # 35
        (-112.327, 0.1, None),
        (40.488, 3.35, (1.49782, 82.57)),
        (72.067, 54.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11079575B2/example-2")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
