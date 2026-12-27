"""US7532410B2/embodiment-1: zoom lens, 12 elements, 14.68 to 17.62 mm, f/1.6 to 1.83. Optiland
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
    1: (14.68, 1.6, 7.47, 22.44, 0.98, 0.92, -0.119265),
    2: (17.62, 1.83, 1.0, 21.49, 5.8, 3.51, -0.16886),
}


def rows(d8, d10, d14, d21, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (73.338, 3.98, (1.7725, 49.6)),  # 1: stop
        (-518.142, 0.2, None),
        (43.119, 1.5, (1.713, 53.9)),
        (16.413, 6.69, None),
        (-36.852, 1.5, (1.8061, 33.3)),  # 5
        (33.188, 9.3, None),
        (-68.82, 2.9, (1.72825, 28.3)),
        (-30.826, d8, None),
        (64.312, 3.4, (1.834, 37.2)),
        (-85.737, d10, None),  # 10
        (-207.056, 1.1, (1.84666, 23.8)),
        (97.404, 0.21, None),
        (53.243, 4.1, (1.60311, 60.6)),
        (-30.505, d14, None),
        (20.287, 1.2, (1.60342, 38)),  # 15
        (14.445, 5.09, None),
        (-13.137, 1.2, (1.8061, 33.3)),
        (51.222, 5.97, (1.60311, 60.6)),
        (-20.096, 0.2, None),
        (138.565, 5.12, (1.56384, 60.8)),  # 20
        (-27.4, d21, None),
        (51.568, 4.61, (1.60311, 60.6)),
        (-62.598, 11.0, None),
        (INF, 24.2, (1.5168, 64.2)),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7532410B2/embodiment-1")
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
