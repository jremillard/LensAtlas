"""US12474559B2/example-2: microscope objective, 15 elements, 8 mm, NA 1.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d14
    1: (17.6, 1.2),
    2: (17.6, 1.3),
    3: (17.6, 1.41),
}


def rows(d14):
    """Radius, thickness, index."""
    return [
        (15.0939, 3.6, 1.90265),  # 1
        (33.2658, 3.9, 1.48749),
        (8.4881, 7.2, None),
        (-11.0936, 2.0, 1.73211),
        (51.7642, 4.95, 1.49782),  # 5
        (-11.6946, 0.2, None),
        (35.3961, 5.4, 1.433852),
        (-12.1897, 1.1, 1.83481),
        (-64.1476, d14, None),
        (28.4525, 6.4, 1.43425),  # 10
        (-15.2502, 1.2, 1.552981),
        (23.2638, 5.7, 1.49782),
        (-28.6744, 0.3, None),
        (36.7883, 1.1, 1.6968),
        (16.9703, 6.0, 1.433852),  # 15
        (-31.67, 0.2, None),
        (14.366, 4.2, 1.49782),
        (238.8473, 0.2, None),
        (7.5676, 3.5, 1.59319),
        (12.0414, 0.2, None),  # 20
        (5.2189, 3.75, 2.16121),
        (1.4415, 0.8, 1.458504),
        (INF, 0.53892, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12474559B2/example-2")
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
