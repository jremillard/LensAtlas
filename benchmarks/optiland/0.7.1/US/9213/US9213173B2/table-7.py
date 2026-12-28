"""US9213173B2/table-7: zoom lens, 13 elements, 82.4 to 156 mm, f/4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d6, d14, d18, d23
    1: (82.4, 4.6, 18.8, 75.38, 5.0, 34.42, 86.968644),
    2: (105.0, 4.6, 14.8, 43.63, 10.69, 28.72, 92.671561),
    3: (156.0, 4.6, 10.0, 7.41, 22.97, 16.45, 104.932065),
}


def rows(d6, d14, d18, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (72.454, 2.5, (1.6968, 55.5)),  # 1
        (42.058, 10.67, None),
        (-547.949, 2.5, (1.60311, 60.7)),
        (124.689, 1.13, None),
        (54.858, 5.88, (1.80518, 25.4)),  # 5
        (79.855, d6, None),
        (220.609, 7.13, (1.8044, 39.6)),
        (-46.37, 2.0, (1.80518, 25.5)),
        (-245.85, 0.1, None),
        (59.262, 4.5, (1.744, 44.9)),  # 10
        (246.738, 3.93, None),
        (114.143, 2.0, (1.54072, 47.2)),
        (21.44, 11.3, (1.497, 81.6)),
        (99.781, d14, None),
        (INF, 2.4, None),  # 15: stop
        (-73.502, 3.92, (1.85026, 32.3)),
        (-34.368, 2.0, (1.62299, 58.2)),
        (70.209, d18, None),
        (-153.438, 4.7, (1.497, 81.6)),
        (-52.229, 0.1, None),  # 20
        (79.355, 7.5, (1.48749, 70.2)),
        (-50.297, 2.0, (1.816, 46.6)),
        (-230.428, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9213173B2/table-7")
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
