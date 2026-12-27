"""US11484187B2/example-8: zoom lens, 9 elements, 1.01 to 1.07 mm, f/5.66 to 5.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 11

POSITIONS = {  # focal length, F-number, d8, d14, d23
    1: (1.01, 5.66, 0.26, 0.62, -0.090136),
    2: (1.07, 5.74, 0.6, 0.284, -0.355244),
}


def rows(d8, d14, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number) at the e line."""
    return [
        (INF, 0.3, (1.77066, 71.8)),  # 1
        (0.7265, 0.51, None),
        (INF, 0.3, (1.523, 65.1)),
        (INF, 0.11, None),
        (-2.1754, 0.52, (1.51825, 63.9)),  # 5
        (-1.5852, 0.08, None),
        (2.6313, 0.77, (1.82017, 46.4)),
        (-2.4479, d8, None),
        (-6.3004, 0.31, (2.01169, 28.1)),
        (-11.9369, 0.02, None),  # 10
        (INF, 0.0, None),  # 11: stop
        (14.9442, 0.4, (2.01169, 28.1)),
        (-2.3569, 0.3, (1.85504, 23.6)),
        (1.5468, d14, None),
        (6.7294, 0.48, (1.88815, 40.5)),  # 15
        (-8.405, 0.08, None),
        (1.5307, 0.93, (1.73234, 54.5)),
        (-2.1409, 0.3, (2.01169, 28.1)),
        (11.0751, 0.45, None),
        (INF, 0.4, (1.51825, 64.1)),  # 20
        (INF, 0.02, (1.515, 64)),
        (INF, 0.5, (1.6135, 50.5)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11484187B2/example-8")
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
