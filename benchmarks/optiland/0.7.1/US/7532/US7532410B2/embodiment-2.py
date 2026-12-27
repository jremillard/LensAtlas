"""US7532410B2/embodiment-2: zoom lens, 12 elements, 14.67 to 17.61 mm, f/1.6 to 1.83. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d8, d10, d14, d21, d25
    1: (14.67, 1.6, 8.13, 22.71, 0.98, 0.97, -0.106107),
    2: (17.61, 1.83, 2.67, 20.83, 7.62, 1.68, -0.160168),
}


def rows(d8, d10, d14, d21, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (62.205, 4.37, (1.713, 53.9)),  # 1: stop
        (-536.909, 0.2, None),
        (40.484, 1.5, (1.713, 53.9)),
        (15.541, 6.93, None),
        (-33.76, 1.5, (1.8061, 33.3)),  # 5
        (33.76, 7.32, None),
        (-47.203, 2.9, (1.6727, 32.2)),
        (-25.874, d8, None),
        (54.586, 3.5, (1.8061, 33.3)),
        (-82.783, d10, None),  # 10
        (186.153, 1.1, (1.84666, 23.8)),
        (45.957, 0.9, None),
        (44.322, 4.1, (1.60311, 60.6)),
        (-33.392, d14, None),
        (23.364, 1.2, (1.51742, 52.2)),  # 15
        (15.553, 4.89, None),
        (-14.025, 1.2, (1.8061, 33.3)),
        (38.557, 5.95, (1.6516, 58.5)),
        (-22.481, 0.2, None),
        (150.568, 4.57, (1.60311, 60.6)),  # 20
        (-31.843, d21, None),
        (53.254, 4.86, (1.60311, 60.6)),
        (-53.254, 11.0, None),
        (INF, 24.2, (1.5168, 64.2)),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7532410B2/embodiment-2")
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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
