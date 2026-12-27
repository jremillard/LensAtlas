"""US11175486B2/example-1: zoom lens, 30 elements, 20.408 to 783.652 mm, f/4.09 to 7.56. Optiland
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
    1: (20.408, 4.09, 3.934, 181.616, 2.79),
    2: (403.663, 5.91, 117.986, 28.877, 41.476),
    3: (783.652, 7.56, 126.311, 2.912, 59.116),
}


def rows(d6, d15, d22):
    """Surfaces 1 to 56: radius, thickness, (index, Abbe number)."""
    return [
        (163.96092, 4.62, (1.5168, 64.2)),  # 1
        (96.285, 21.5, (1.497, 81.61)),
        (-338.06902, 0.58, None),
        (137.43775, 15.32, (1.497, 81.61)),
        (-260.63, 3.5, (1.744, 44.79)),  # 5
        (260.63, d6, None),
        (63.10397, 6.49, (1.72825, 28.46)),
        (204.26641, 2.3, None),
        (141.68875, 2.79, (1.8, 29.84)),
        (34.01585, 4.36, None),  # 10
        (-44.83001, 1.3, (1.713, 53.87)),
        (INF, 1.49, None),
        (-64.24011, 4.64, (1.7847, 26.29)),
        (-19.576, 1.52, (1.713, 53.87)),
        (270.71408, d15, None),  # 15
        (118.04239, 4.05, (1.497, 81.61)),
        (-118.04239, 0.84, None),
        (64.74687, 3.45, (1.497, 81.61)),
        (-457.11245, 0.58, None),
        (56.3446, 1.35, (1.91082, 35.25)),  # 20
        (28.754, 4.79, (1.53775, 74.7)),
        (INF, d22, None),
        (INF, 2.0, None),  # 23: stop
        (409.77796, 2.62, (1.7552, 27.51)),
        (-58.17484, 1.02, None),  # 25
        (-30.77057, 1.07, (1.90366, 31.31)),
        (154.56063, 1.03, None),
        (154.03867, 4.8, (1.51823, 58.9)),
        (-25.275, 2.04, None),
        (-83.47839, 0.98, (1.72916, 54.67)),  # 30
        (59.3048, 1.44, None),
        (-56.45314, 0.98, (1.51823, 58.9)),
        (179.83407, 0.86, None),
        (19.01592, 3.94, (1.7847, 26.29)),
        (55.50841, 2.92, None),  # 35
        (INF, 1.17, (1.60342, 38.03)),
        (17.3157, 4.53, None),
        (43.63107, 3.41, (1.64769, 33.79)),
        (-43.63107, 0.65, None),
        (22.08306, 4.91, (1.5168, 64.2)),  # 40
        (-29.688, 1.02, (1.80518, 25.42)),
        (169.64153, 6.22, None),
        (-42.89578, 0.97, (1.7725, 49.6)),
        (16.619, 2.94, (1.6398, 34.47)),
        (44.40263, 1.13, None),  # 45
        (-53.43193, 0.96, (1.713, 53.87)),
        (40.21628, 1.7, None),
        (37.15605, 4.29, (1.51742, 52.43)),
        (-19.43486, 20.44, None),
        (42.43698, 2.03, (1.76182, 26.52)),  # 50
        (165.62751, 1.48, None),
        (103.2383, 3.72, (1.53775, 74.7)),
        (-23.322, 2.2, (1.90366, 31.31)),
        (-340.09512, 9.584, None),
        (INF, 2.85, (1.5168, 64.2)),  # 55
        (INF, 0.484, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11175486B2/example-1")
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
