"""US10678030B2/example-3: zoom lens, 15 elements, 68.6 to 294 mm, f/4.69 to 6.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d21, d24, d26
    1: (68.6, 4.69, 11.87, 4.964, 29.909, 3.666, 20.866, 38.513228),
    2: (100.0, 4.72, 8.02, 31.058, 24.05, 4.368, 20.163, 38.726259),
    3: (294.0, 6.1, 2.73, 63.669, 2.0, 2.697, 21.834, 64.722668),
}


def rows(d5, d10, d21, d24, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (100.012, 5.59, (1.5168, 63.88)),  # 1
        (-356.7115, 0.2, None),
        (87.0822, 1.5, (1.62004, 36.4)),
        (36.8924, 7.184, (1.5168, 63.88)),
        (131.1594, d5, None),  # 5
        (-122.1413, 1.0, (1.6968, 55.52)),
        (20.491, 3.496, (1.80518, 25.45)),
        (49.8357, 2.47, None),
        (-48.8699, 1.0, (1.7725, 49.62)),
        (8360.2394, d10, None),  # 10
        (56.6713, 3.785, (1.58913, 61.22)),
        (-64.2309, 0.2, None),
        (35.4309, 4.669, (1.48749, 70.31)),
        (-48.4394, 1.0, (1.801, 34.92)),
        (159.7328, 1.86, None),  # 15
        (INF, 16.684, None),  # 16: stop
        (57.8297, 1.0, (1.801, 34.92)),
        (19.6163, 4.946, (1.48749, 70.31)),
        (-96.4204, 0.2, None),
        (27.1066, 2.717, (1.62004, 36.4)),  # 20
        (65.2029, d21, None),
        (-157.1131, 3.395, (1.64769, 33.73)),
        (-22.3553, 1.0, (1.56883, 56)),
        (25.0407, d24, None),
        (46.5745, 2.5, (1.62004, 36.4)),  # 25
        (60.0, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10678030B2/example-3")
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
