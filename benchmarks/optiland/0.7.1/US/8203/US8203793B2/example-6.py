"""US8203793B2/example-6: zoom lens, 12 elements, 45.21 to 58.6 mm, f/2.5 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, d6, d8, d13, d17, d27
    1: (45.21, 2.5, 17.54, 16.92, 1.56, 6.65, 17.74),
    2: (51.49, 2.74, 13.39, 13.6, 9.02, 6.66, 17.38),
    3: (58.6, 3.0, 10.0, 8.5, 16.79, 7.38, 16.94),
}


def rows(d6, d8, d13, d17, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (140.639, 7.3, (1.713, 53.9)),  # 1
        (-906.576, 0.2, None),
        (67.153, 2.0, (1.48749, 70.2)),
        (31.37, 10.25, None),
        (-136.087, 1.6, (1.48749, 70.2)),  # 5
        (31.328, d6, None),
        (40.004, 4.25, (1.84666, 23.8)),
        (250.89, d8, None),
        (INF, 3.5, None),  # 9: stop
        (91.061, 7.1, (1.7725, 49.6)),  # 10
        (-26.626, 0.0, None),
        (-26.642, 1.6, (1.80518, 25.4)),
        (-202.819, d13, None),
        (92.046, 5.0, (1.7725, 49.6)),
        (-43.002, 0.9, None),  # 15
        (-32.892, 1.5, (1.80518, 25.4)),
        (51.153, d17, None),
        (-39.174, 1.8, (1.8466, 23.5)),
        (142.329, 0.0, None),
        (134.628, 10.0, (1.53996, 59.5)),  # 20
        (-43.142, 0.2, None),
        (32156.517, 6.1, (1.84666, 23.8)),
        (-69.892, 0.2, None),
        (153.672, 10.1, (1.77071, 23)),
        (-120.548, 5.0, None),  # 25
        (INF, 39.0, (1.51633, 64.1)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8203793B2/example-6")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
