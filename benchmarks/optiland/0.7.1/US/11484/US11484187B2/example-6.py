"""US11484187B2/example-6: zoom lens, 9 elements, 0.95 to 1.03 mm, f/5.51 to 5.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d9, d14, d23
    1: (0.95, 5.51, 0.26, 0.62, -0.057896),
    2: (1.03, 5.75, 0.565, 0.315, -0.304527),
}


def rows(d9, d14, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number) at the e line."""
    return [
        (INF, 0.3, (1.77066, 71.8)),  # 1
        (0.703, 0.43, None),
        (INF, 0.3, (1.523, 65.1)),
        (INF, 0.152, None),
        (-2.439, 0.3, (2.01169, 28.1)),  # 5
        (INF, 0.45, (1.73234, 54.7)),
        (-1.5821, 0.03, None),
        (3.175, 0.73, (1.82017, 46.4)),
        (-2.4256, d9, None),
        (-4.6121, 0.31, (2.01169, 28.1)),  # 10
        (INF, 0.0, None),
        (INF, 0.02, None),  # 12: stop
        (2.4154, 0.72, (1.9343, 18.7)),
        (1.1456, d14, None),
        (2.7365, 0.48, (1.88815, 40.5)),  # 15
        (-77.2763, 0.08, None),
        (1.6566, 0.94, (1.73234, 54.5)),
        (-1.5656, 0.3, (2.01169, 28.1)),
        (-1469.9702, 0.41, None),
        (INF, 0.4, (1.51825, 64.1)),  # 20
        (INF, 0.02, (1.515, 64)),
        (INF, 0.5, (1.6135, 50.5)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11484187B2/example-6")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterialE(*glass) if glass else "air",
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
