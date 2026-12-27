"""US8331035B2/example-3: zoom lens, 13 elements, 40.88 to 146.91 mm, f/4.08 to 5.71. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, d4, d10, d22, d26
    1: (40.88, 4.08, 1.17, 17.62, 9.49, 16.81),
    2: (77.42, 4.39, 35.49, 5.12, 10.87, 19.99),
    3: (146.91, 5.71, 56.69, 1.0, 1.23, 44.75),
}


def rows(d4, d10, d22, d26):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (74.021, 5.1, (1.48749, 70.23)),  # 1
        (-95.003, 1.02, None),
        (-92.454, 2.1, (1.80518, 25.42)),
        (-182.076, d4, None),
        (2229.024, 1.0, (1.72916, 54.68)),  # 5
        (19.773, 1.26, None),
        (20.95, 2.01, (1.84666, 23.78)),
        (38.779, 1.95, None),
        (-32.76, 1.0, (1.713, 53.87)),
        (-88.704, d10, None),  # 10
        (INF, 1.7, None),  # 11: stop
        (56.044, 2.28, (1.51633, 64.14)),
        (-64.509, 0.14, None),
        (21.499, 4.22, (1.48749, 70.23)),
        (-40.786, 1.0, (1.90366, 31.32)),  # 15
        (-148.154, 9.23, None),
        (-43.203, 1.8, (1.834, 37.16)),
        (26.121, 2.72, None),
        (93.813, 2.7, (1.51633, 64.14)),
        (-26.277, 0.14, None),  # 20
        (29.694, 2.65, (1.60311, 60.64)),
        (-78.103, d22, None),
        (-35.969, 0.9, (1.634, 22.88)),
        (-22.585, 4.38, None),
        (-19.718, 1.0, (1.57099, 50.8)),  # 25
        (87.496, d26, None),
        (INF, 4.7, (1.51633, 64.14)),
        (INF, 1.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8331035B2/example-3")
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
