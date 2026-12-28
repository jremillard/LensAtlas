"""US11640048B2/example-1: zoom lens, 14 elements, 103 to 388.5 mm, f/5 to 7.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d8, d14, d19, d21, d24
    1: (103.0, 5.0, 11.86, 5.5, 26.2, 56.54, 29.72, 9.63, 38.4),
    2: (200.0, 6.26, 6.17, 57.13, 14.37, 36.33, 18.99, 20.36, 58.61),
    3: (388.5, 7.1, 3.19, 106.68, 3.01, 16.93, 2.0, 37.35, 78.01),
}


def rows(d5, d8, d14, d19, d21, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (111.282, 4.89, (1.48749, 70.2)),  # 1
        (4709.206, 0.2, None),
        (134.167, 2.5, (1.7432, 49.3)),
        (61.569, 6.64, (1.497, 81.5)),
        (403.791, d5, None),  # 5
        (-126.378, 1.3, (1.804, 46.5)),
        (29.248, 3.36, (2.001, 29.1)),
        (61.656, d8, None),
        (380.145, 2.24, (1.8919, 37.1)),
        (38.497, 4.2, (1.59282, 68.6)),  # 10
        (-145.198, 0.2, None),
        (51.967, 2.62, (1.72825, 28.5)),
        (203.62, 2.39, None),
        (INF, d14, None),  # 14: stop
        (1813.855, 1.3, (2.001, 29.1)),  # 15
        (56.675, 4.92, (1.48749, 70.2)),
        (-62.454, 0.2, None),
        (62.951, 3.71, (1.734, 51.5)),
        (-210.367, d19, None),
        (357.436, 1.3, (1.497, 81.5)),  # 20
        (42.882, d21, None),
        (246.554, 6.0, (1.80809, 22.8)),
        (-84.837, 1.63, (1.713, 53.9)),
        (56.3, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11640048B2/example-1")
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
