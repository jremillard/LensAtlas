"""US8331035B2/example-2: zoom lens, 13 elements, 40.91 to 146.95 mm, f/4.08 to 5.71. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d21, d25
    1: (40.91, 4.08, 0.9, 17.62, 10.09, 17.1),
    2: (77.49, 4.39, 36.13, 5.12, 10.77, 20.3),
    3: (146.95, 5.71, 56.5, 1.0, 1.39, 44.85),
}


def rows(d3, d9, d21, d25):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (76.255, 5.1, (1.48749, 70.23)),  # 1
        (-86.712, 2.1, (1.80518, 25.42)),
        (-162.511, d3, None),
        (3399.854, 1.0, (1.72916, 54.68)),
        (17.987, 1.15, None),  # 5
        (19.203, 2.25, (1.84666, 23.78)),
        (37.086, 1.61, None),
        (-34.84, 1.0, (1.713, 53.87)),
        (-84.392, d9, None),
        (INF, 1.5, None),  # 10: stop
        (46.995, 2.38, (1.51633, 64.14)),
        (-59.183, 0.28, None),
        (22.545, 4.06, (1.48749, 70.23)),
        (-41.326, 1.0, (1.90366, 31.32)),
        (782.855, 9.42, None),  # 15
        (-87.571, 1.8, (1.834, 37.16)),
        (26.47, 3.1, None),
        (100.099, 2.6, (1.51633, 64.14)),
        (-28.402, 0.15, None),
        (28.981, 2.55, (1.60311, 60.64)),  # 20
        (-101.096, d21, None),
        (-45.486, 0.59, (1.63387, 23.38)),
        (-26.259, 4.47, None),
        (-22.469, 1.0, (1.57099, 50.8)),
        (51.356, d25, None),  # 25
        (INF, 4.5, (1.51633, 64.14)),
        (INF, 1.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8331035B2/example-2")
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
