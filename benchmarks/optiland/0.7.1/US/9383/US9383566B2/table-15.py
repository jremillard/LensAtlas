"""US9383566B2/table-15: microscope zoom lens, 17 elements, 38.2 to 518.9 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # entrance pupil diameter (printed for the strongest magnification), d14, d17, d18, d21
    1: (10.0, 2.424, 1.0, 1.0, 85.232),
    2: (10.0, 30.866, 20.0, 26.82, 11.969),
    3: (10.0, 83.838, 1.0, 1.157, 3.66),
}


def rows(d14, d17, d18, d21):
    """Radius, thickness, index."""
    return [
        (INF, 38.333, None),  # 1
        (27.3862, 4.444, 1.43875),
        (-11.4894, 0.889, 1.51633),
        (-31.6061, 0.444, None),
        (119800.0, 4.444, 1.48749),  # 5
        (-31.1465, 0.889, 1.6134),
        (-151.4758, 33.881, None),
        (INF, 13.547, None),
        (110.2, 1.8, 1.58913),
        (17.116, 5.0, 1.51742),  # 10
        (-37.812, 0.5, None),
        (110.2, 3.5, 1.80518),
        (-45.003, 2.0, 1.738),
        (50.948, d14, None),
        (45.504, 1.8, 1.74),  # 15
        (18.7324, 4.0236, 1.56883),
        (-36.6004, d17, None),
        (INF, d18, None),
        (36.6004, 4.024, 1.56883),
        (-18.7324, 1.8, 1.74),  # 20
        (-45.504, d21, None),
        (-14.9733, 1.1, 1.741),
        (-26.923, 2.601, None),
        (24.4003, 2.8, 1.834),
        (6.3612, 1.1, 1.741),  # 25
        (15.8988, 1.3, None),
        (36.2466, 1.1, 1.72047),
        (-7.695, 2.5, 1.48749),
        (11.4988, 48.606, None),
        (INF, 0.20218, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9383566B2/table-15")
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
    out[f"f_{position}"] = value(build(rows(*spaces), epd).paraxial.f2())
print(json.dumps(out))
