"""US12704705B2/example-1: microscope objective, 17 elements, 3 mm, NA 1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given here

POSITIONS = {  # entrance pupil diameter, d7, d10, d13, d20, d28, d29
    1: (7.2069, 8.0, 5.0, 1.5, 1.5, 0.2998, 1.5),
    2: (7.2069, 8.15, 4.85, 1.5, 1.5, 0.2998, 1.5),
    3: (7.2341, 7.95, 5.05, 1.1, 1.9, 0.2587, 1.55),
}


def rows(d7, d10, d13, d20, d28, d29):
    """Radius, thickness, index."""
    return [
        (7.030925, 3.0, 1.808095),  # 1
        (8.191009, 2.0, 1.658441),
        (4.548629, 2.0, None),
        (-6.384699, 3.0, 1.834),
        (-35.074601, d7, None),  # 5
        (INF, 1.5, 1.740769),
        (-30.0, 1.5, 1.740999),
        (INF, d10, None),
        (-103.701768, 1.0, 1.749504),
        (66.391333, 4.0, 1.433849),  # 10
        (-14.754377, d13, None),
        (81.574927, 5.0, 1.433849),
        (-12.066221, 1.0, 1.654115),
        (-38.717649, 0.3, None),
        (19.406258, 5.0, 1.433849),  # 15
        (-20.266939, 1.0, 1.613397),
        (12.458859, 5.0, 1.433849),
        (-65.806008, d20, None),
        (13.730482, 6.0, 1.433849),
        (-22.556592, 1.0, 1.595509),  # 20
        (-40.827426, 0.3, None),
        (8.164684, 3.5, 1.834),
        (9.252856, 0.3, None),
        (5.444674, 4.0, 1.882997),
        (6.4851, 0.7484, 1.45846),  # 25
        (INF, d28, 1.43906),
        (INF, d29, 1.59048),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US12704705B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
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
    lens = build(rows(*spaces), epd)
    if position in (1,):  # printed only there
        out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
