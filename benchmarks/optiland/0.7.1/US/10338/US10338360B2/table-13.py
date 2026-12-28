"""US10338360B2/table-13: zoom lens, 14 elements, 55.918 to 288.865 mm, f/4.5 to 6.6. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d10, d16, d22, d26
    1: (55.918, 4.5, 14.6, 14.862, 33.68, 8.044, 3.01, 51.995941),
    2: (99.787, 5.15, 8.0, 50.781, 24.407, 6.911, 3.088, 62.321878),
    3: (288.865, 6.6, 2.8, 89.532, 3.0, 9.036, 4.823, 79.876936),
}


def rows(d5, d10, d16, d22, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (71.045, 5.94, (1.48749, 70.24)),  # 1
        (3575.886, 0.15, None),
        (103.355, 1.7, (1.7859, 44.2)),
        (43.306, 8.27, (1.48749, 70.24)),
        (230.704, d5, None),  # 5
        (-331.517, 1.2, (1.7859, 44.2)),
        (17.191, 2.96, (1.84666, 23.78)),
        (81.364, 2.101, None),
        (-47.539, 1.1, (1.91082, 35.25)),
        (203.654, d10, None),  # 10
        (166.532, 3.22, (1.72916, 54.68)),
        (-97.847, 0.4, None),
        (26.367, 4.92, (1.497, 81.55)),
        (-38.149, 1.2, (1.8061, 33.27)),
        (650.959, 2.7, None),  # 15
        (INF, d16, None),  # 16: stop
        (65.122, 1.1, (1.8061, 33.27)),
        (25.718, 1.242, None),
        (105.74, 4.54, (1.58913, 61.13)),
        (-50.907, 0.2, None),  # 20
        (24.182, 3.73, (1.58313, 59.37)),
        (-485.636, d22, None),
        (-115.093, 2.11, (1.84666, 23.78)),
        (-37.242, 1.952, None),
        (-33.786, 1.0, (1.755, 52.32)),  # 25
        (31.19, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10338360B2/table-13")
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
