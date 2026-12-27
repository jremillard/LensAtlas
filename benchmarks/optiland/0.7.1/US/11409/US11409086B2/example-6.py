"""US11409086B2/example-6: zoom lens, 17 elements, 51.27 to 244.63 mm, f/4.64 to 6.43. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d12, d24, d27, d31
    1: (51.27, 4.64, 16.2, 11.4, 36.081, 4.763, 28.854, 17.347),
    2: (86.15, 5.28, None, 34.72, 22.431, 7.799, 24.848, 23.137),
    3: (244.63, 6.43, None, 70.201, 3.0, 3.0, 26.29, 40.477),
}


def rows(d5, d12, d24, d27, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (93.47132, 4.09, (1.5168, 64.1)),  # 1
        (-1133.5775, 0.1, None),
        (117.3809, 2.3, (1.60342, 38)),
        (41.0576, 6.3, (1.48749, 70.3)),
        (450.0, d5, None),  # 5
        (268.8, 1.2, (1.79952, 42.1)),
        (48.94615, 2.3, None),
        (-47.17533, 1.2, (1.795, 45.3)),
        (47.57821, 2.22, (1.94595, 18)),
        (-261.40114, 0.65, None),  # 10
        (-88.50282, 1.0, (1.95375, 32.3)),
        (-457.30902, d12, None),
        (74.4532, 4.69, (1.497, 81.6)),
        (-26.85628, 1.25, (1.90366, 31.3)),
        (-70.82707, 0.1, None),  # 15
        (34.87737, 2.53, (1.56883, 56)),
        (753.45804, 2.0, None),
        (INF, 14.926, None),  # 18: stop
        (63.90081, 1.65, (1.902, 25.3)),
        (26.1526, 0.955, None),  # 20
        (85.0, 2.21, (1.744, 44.8)),
        (-85.0001, 0.1, None),
        (24.32112, 2.36, (1.744, 44.8)),
        (64.74483, d24, None),
        (40.01001, 2.49, (1.80518, 25.4)),  # 25
        (-52.73825, 1.25, (1.8044, 39.6)),
        (21.52211, d27, None),
        (-39.08091, 3.32, (1.56384, 60.7)),
        (-20.68916, 0.32, None),
        (-24.78916, 1.25, (1.91082, 35.2)),  # 30
        (-53.86318, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11409086B2/example-6")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
