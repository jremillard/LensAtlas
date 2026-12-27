"""US11409086B2/example-5: zoom lens, 16 elements, 51.41 to 242.92 mm, f/4.64 to 6.17. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d10, d22, d25, d29
    1: (51.41, 4.64, 16.1, 11.8, 39.007, 6.543, 30.077, 16.655),
    2: (86.25, 5.14, None, 35.13, 24.446, 9.225, 23.599, 25.663),
    3: (242.92, 6.17, None, 72.602, 3.0, 3.0, 25.088, 43.155),
}


def rows(d5, d10, d22, d25, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (89.5111, 3.9, (1.5168, 64.1)),  # 1
        (-6223.1448, 0.1, None),
        (121.4213, 2.3, (1.60342, 38)),
        (42.3807, 6.292, (1.48749, 70.3)),
        (500.0001, d5, None),  # 5
        (6605.0198, 0.98, (1.7725, 49.6)),
        (45.1006, 2.29, None),
        (-41.1183, 1.2, (1.7859, 44.2)),
        (62.1066, 2.079, (1.94595, 18)),
        (-284.9, d10, None),  # 10
        (90.4966, 4.093, (1.497, 81.6)),
        (-25.5774, 1.3, (1.85026, 32.4)),
        (-63.8809, 0.1, None),
        (33.0967, 2.552, (1.5168, 64.1)),
        (190.9028, 2.0, None),  # 15
        (INF, 13.262, None),  # 16: stop
        (81.0, 1.3, (1.71736, 29.6)),
        (28.8513, 1.055, None),
        (90.0, 2.05, (1.71999, 50.3)),
        (-84.724, 0.1, None),  # 20
        (30.6025, 2.0, (1.71999, 50.3)),
        (101.0101, d22, None),
        (40.743, 2.8, (1.79504, 28.7)),
        (-34.7191, 1.3, (1.8044, 39.6)),
        (22.0813, d25, None),  # 25
        (-38.895, 3.054, (1.61272, 58.5)),
        (-21.0897, 0.1, None),
        (-25.0054, 1.25, (1.91082, 35.2)),
        (-52.2528, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11409086B2/example-5")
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
