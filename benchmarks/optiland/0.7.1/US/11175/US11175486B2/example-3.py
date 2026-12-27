"""US11175486B2/example-3: zoom lens, 30 elements, 20.858 to 800.963 mm, f/4.08 to 8.46. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 23

POSITIONS = {  # focal length, F-number, d6, d15, d22
    1: (20.858, 4.08, 3.147, 198.937, 3.008),
    2: (412.58, 6.12, 136.416, 30.782, 37.893),
    3: (800.963, 8.46, 146.435, 4.557, 54.1),
}


def rows(d6, d15, d22):
    """Surfaces 1 to 56: radius, thickness, (index, Abbe number)."""
    return [
        (153.14642, 4.62, (1.48749, 70.24)),  # 1
        (119.90697, 17.426, (1.43875, 94.94)),
        (-379.00477, 4.787, None),
        (141.77259, 18.96, (1.43875, 94.94)),
        (-273.90488, 4.693, (1.72, 50.23)),  # 5
        (273.90488, d6, None),
        (65.27759, 4.078, (1.8044, 39.58)),
        (285.11784, 8.892, None),
        (163.37208, 1.0, (1.801, 34.97)),
        (31.62047, 4.598, None),  # 10
        (-35.30917, 1.35, (1.603, 65.44)),
        (-2518.69717, 1.011, None),
        (-88.03746, 5.31, (1.8, 29.84)),
        (-19.99, 2.847, (1.713, 53.87)),
        (204.67501, d15, None),  # 15
        (123.62862, 3.364, (1.497, 81.61)),
        (-123.62862, 0.1, None),
        (60.47216, 4.216, (1.497, 81.61)),
        (-384.0671, 1.041, None),
        (54.73233, 1.528, (1.91082, 35.25)),  # 20
        (27.77296, 5.251, (1.53775, 74.7)),
        (3603283.43849, d22, None),
        (INF, 2.245, None),  # 23: stop
        (602.51577, 2.673, (1.738, 32.33)),
        (-59.08468, 0.948, None),  # 25
        (-30.21297, 1.39, (1.83481, 42.72)),
        (98.34118, 2.107, None),
        (103.99476, 5.012, (1.51823, 58.9)),
        (-25.3538, 2.0, None),
        (-111.53786, 0.98, (1.717, 47.93)),  # 30
        (58.82104, 0.98, None),
        (-121.78147, 0.6, (1.72, 46.02)),
        (91.83917, 0.1, None),
        (18.60403, 3.485, (1.8, 29.84)),
        (42.53239, 2.373, None),  # 35
        (1000.95384, 0.9, (1.6134, 44.27)),
        (18.27933, 2.57, None),
        (43.84423, 3.344, (1.65412, 39.68)),
        (-43.84423, 0.1, None),
        (22.14998, 4.671, (1.51742, 52.43)),  # 40
        (-31.40728, 1.0, (1.85478, 24.8)),
        (293.64878, 5.879, None),
        (-43.28059, 0.95, (1.7725, 49.6)),
        (15.82058, 2.917, (1.6398, 34.47)),
        (43.43988, 1.033, None),  # 45
        (-54.17857, 1.057, (1.713, 53.87)),
        (39.49767, 1.54, None),
        (38.92857, 4.292, (1.51742, 52.43)),
        (-19.20102, 19.99, None),
        (41.1219, 2.011, (1.80518, 25.42)),  # 50
        (152.15703, 0.975, None),
        (129.06454, 3.635, (1.53775, 74.7)),
        (-22.73211, 1.0, (1.834, 37.21)),
        (-396.54954, 10.22, None),
        (INF, 1.0, (1.5168, 64.2)),  # 55
        (INF, 0.903, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11175486B2/example-3")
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
    # From surface 54, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[53:-1])
    )
print(json.dumps(out))
