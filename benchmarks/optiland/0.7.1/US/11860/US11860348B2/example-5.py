"""US11860348B2/example-5: zoom lens, 22 elements, 205 to 389 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 27

POSITIONS = {  # focal length, F-number, half field, d7, d17, d22
    1: (205.0, 4.12, 6.02, 35.1, 28.64, 38.4),
    2: (301.98, 4.12, 4.1, 58.63, 14.57, 28.94),
    3: (389.0, 4.12, 3.18, 69.7, 2.0, 30.44),
}


def rows(d7, d17, d22):
    """Surfaces 1 to 40: radius, thickness, (index, Abbe number)."""
    return [
        (181.344, 10.48, (1.497, 81.5)),  # 1
        (-496.472, 33.41, None),
        (181.33, 9.62, (1.43875, 94.7)),
        (-240.523, 1.5, (1.83481, 42.7)),
        (298.47, 0.2, None),  # 5
        (158.254, 7.26, (1.43387, 95.1)),
        (-1257.157, d7, None),
        (455.708, 5.46, (1.90366, 31.3)),
        (-81.648, 1.5, (1.59282, 68.6)),
        (70.48, 2.87, None),  # 10
        (1543.213, 1.5, (1.59282, 68.6)),
        (102.636, 3.67, (1.90366, 31.3)),
        (860.825, 1.08, None),
        (-244.951, 1.5, (1.59282, 68.6)),
        (262.498, 3.66, None),  # 15
        (-63.775, 1.5, (1.83481, 42.7)),
        (258.606, d17, None),
        (107.388, 4.93, (1.497, 81.5)),
        (-184.438, 0.2, None),
        (95.447, 1.5, (1.834, 37.2)),  # 20
        (45.866, 6.76, (1.497, 81.5)),
        (-681.97, d22, None),
        (-63.568, 1.5, (1.76182, 26.5)),
        (-94.759, 0.2, None),
        (56.749, 6.84, (1.53775, 74.7)),  # 25
        (-208.996, 2.0, None),
        (INF, 29.61, None),  # 27: stop
        (123.622, 3.99, (1.8061, 33.3)),
        (-113.323, 1.5, (1.51633, 64.1)),
        (58.693, 2.9, None),  # 30
        (-120.944, 1.5, (1.6516, 58.5)),
        (56.031, 2.49, None),
        (78.53, 3.67, (1.62299, 58.2)),
        (-875.305, 0.2, None),
        (89.89, 3.99, (1.62299, 58.2)),  # 35
        (-206.504, 3.05, None),
        (-36.547, 1.5, (1.8061, 33.3)),
        (-58.039, 40.0, None),
        (140.268, 3.13, (1.51742, 52.4)),
        (672.633, 61.37, None),  # 40
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11860348B2/example-5")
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
