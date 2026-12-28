"""US5532878A/embodiment-2: microscope objective, 14 elements, 2.66 mm, NA 1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d8, d15
    1: (6.384, 0.4, 1.685),
    2: (6.384, 1.37, 0.715),
    3: (6.384, 1.685, 0.4),
}


def rows(d8, d15):
    """Radius, thickness, index."""
    return [
        (6.967, 2.3, 1.6175),  # 1
        (-10.75, 2.35, 1.6968),
        (4.752, 2.05, None),
        (-3.951, 5.75, 1.52682),
        (38.411, 4.75, 1.49782),  # 5
        (-7.908, d15, None),
        (-34.749, 0.9, 1.64831),
        (19.996, 6.1, 1.43388),
        (-7.457, 1.85, 1.744),
        (-12.952, 0.1, None),  # 10
        (15.801, 5.6, 1.43388),
        (-18.228, 1.1, 1.61266),
        (-54.133, d8, None),
        (9.973, 6.5, 1.49782),
        (-17.365, 0.9, 1.67163),  # 15
        (43.097, 0.1, None),
        (6.903, 2.75, 1.49782),
        (16.374, 0.05, None),
        (3.267, 3.15, 1.90265),
        (1.261, 0.85, 1.45847),  # 20
        (INF, 0.23286, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US5532878A/embodiment-2")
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
