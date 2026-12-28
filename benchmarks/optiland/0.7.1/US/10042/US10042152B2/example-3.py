"""US10042152B2/example-3: microscope objective, 17 elements, 1.8 mm, NA 1.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d1, d2, d13, d16
    1: (4.86, 0.13, 0.2321, 0.4197, 1.0495),
    2: (4.86, 0.17, 0.203, 0.9297, 0.5395),
    3: (4.86, 0.19, 0.1884, 1.1797, 0.2895),
}


def rows(d1, d2, d13, d16):
    """Radius, thickness, index."""
    return [
        (5.1821, 1.8568, 1.738),  # 1
        (11.9643, 0.7233, 1.61336),
        (6.6909, 4.0078, None),
        (-15.1148, 0.7, 1.7725),
        (3.1219, 1.9348, None),  # 5
        (-2.0303, 1.6444, 1.63775),
        (15.3963, 2.5288, 1.497),
        (-4.689, 0.1064, None),
        (24.6607, 0.8, 1.61336),
        (9.4171, 4.967, 1.43875),  # 10
        (-5.9431, 1.0, 1.63775),
        (-9.0865, d16, None),
        (22.6935, 5.735, 1.43875),
        (-7.6694, 1.001, 1.63775),
        (-27.8369, d13, None),  # 15
        (12.7945, 4.4661, 1.43875),
        (-33.0053, 1.0, 1.63775),
        (9.7346, 6.3765, 1.43875),
        (-15.3806, 0.17, None),
        (12.8963, 2.1781, 1.59522),  # 20
        (59.0521, 0.15, None),
        (7.3992, 1.7892, 1.755),
        (10.3682, 0.15, None),
        (3.8145, 2.8477, 1.883),
        (5.5, 1.426, 1.45852),  # 25
        (INF, d2, 1.40409),
        (INF, d1, 1.521),
        (INF, 0.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10042152B2/example-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (epd, *spaces) in POSITIONS.items():
    if position == 2:  # the only setting with a printed focal length
        out[f"f_{position}"] = value(build(rows(*spaces), epd).paraxial.f2())
print(json.dumps(out))
