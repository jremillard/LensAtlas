"""US7295381B2/example-1: zoom lens, 7 elements, 5.66 to 21.51 mm, f/3.18 to 5.97. Optiland 0.7.1.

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
    1: (5.66, 3.18, 20.87, 3.95, 3.96),
    2: (21.51, 5.97, 2.49, 22.67, 3.92),
}


def rows(d4, d12, d14):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-28.404, 0.7, (1.638539, 55.4)),  # 1
        (7.053, 0.65, None),
        (7.505, 1.8, (1.84666, 23.9)),
        (11.801, d4, None),
        (INF, 0.44, None),  # 5: stop
        (27.092, 1.4, (1.834, 37.2)),
        (-62.667, 0.1, None),
        (6.296, 2.15, (1.701536, 41.2)),
        (-13.179, 2.0, (1.805181, 25.4)),
        (4.967, 2.96, None),  # 10
        (12.8, 1.2, (1.834807, 42.7)),
        (-2062.312, d12, None),
        (16.42, 1.5, (1.51633, 64.1)),
        (-54.239, d14, None),
        (INF, 1.3, (1.51633, 64.1)),  # 15
        (INF, 0.503833, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7295381B2/example-1")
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
