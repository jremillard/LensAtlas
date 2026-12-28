"""US10310241B2/table-17: zoom lens, 17 elements, 56.528 to 291.175 mm, f/3.5 to 4.62. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 22

POSITIONS = {  # focal length, F-number, half field, d7, d14, d28, d32
    1: (56.528, 3.5, 14.7, 2.392, 70.809, 3.01, 55.632671),
    2: (132.322, 3.68, 6.1, 53.073, 33.953, 6.631, 55.708279),
    3: (291.175, 4.62, 2.8, 73.932, 3.0, 3.651, 80.367298),
}


def rows(d7, d14, d28, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (132.862, 7.23, (1.48749, 70.24)),  # 1
        (-708.635, 0.15, None),
        (69.897, 7.447, (1.497, 81.55)),
        (136.784, 0.15, None),
        (92.773, 1.695, (1.79952, 42.22)),  # 5
        (46.408, 11.599, (1.497, 81.55)),
        (87.512, d7, None),
        (-520.244, 1.2, (1.7725, 49.6)),
        (30.265, 5.734, (1.80518, 25.43)),
        (412.171, 1.469, None),  # 10
        (-887.405, 1.1, (1.744, 44.79)),
        (81.437, 2.514, None),
        (-65.497, 1.1, (1.834, 37.16)),
        (-371.185, d14, None),
        (86.267, 4.495, (1.48749, 70.24)),  # 15
        (-124.694, 0.2, None),
        (42.457, 3.989, (1.618, 63.33)),
        (546.797, 1.07, None),
        (-142.524, 2.5, (1.85026, 32.27)),
        (93.572, 5.163, (1.497, 81.55)),  # 20
        (-452.005, 2.7, None),
        (INF, 14.795, None),  # 22: stop
        (114.423, 1.1, (1.8061, 33.27)),
        (38.699, 2.064, None),
        (91.308, 4.54, (1.53775, 74.7)),  # 25
        (-71.519, 0.2, None),
        (37.686, 4.752, (1.72916, 54.68)),
        (201.792, d28, None),
        (-223.981, 2.11, (1.78472, 25.68)),
        (-50.837, 1.97, None),  # 30
        (-46.569, 1.0, (1.6968, 55.53)),
        (47.853, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10310241B2/table-17")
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
