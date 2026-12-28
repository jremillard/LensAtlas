"""US7295381B2/example-3: zoom lens, 7 elements, 5.66 to 21.34 mm, f/3.18 to 5.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d12, d14
    1: (5.66, 3.18, 21.26, 3.95, 3.49),
    2: (21.34, 5.96, 2.32, 21.1, 3.19),
}


def rows(d4, d12, d14):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-20.461, 0.7, (1.518229, 58.9)),  # 1
        (7.144, 0.74, None),
        (7.509, 1.8, (1.84666, 23.9)),
        (10.165, d4, None),
        (INF, 0.12, None),  # 5: stop
        (28.847, 1.4, (1.882997, 40.8)),
        (-62.667, 0.1, None),
        (6.434, 2.15, (1.701536, 41.2)),
        (-15.43, 2.0, (1.805181, 25.4)),
        (5.071, 2.76, None),  # 10
        (12.388, 1.2, (1.834807, 42.7)),
        (713.961, d12, None),
        (16.885, 1.5, (1.51633, 64.1)),
        (-38.334, d14, None),
        (INF, 1.3, (1.51633, 64.1)),  # 15
        (INF, 0.588182, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7295381B2/example-3")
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
