"""US9383566B2/table-3: microscope zoom lens, 17 elements, 46.3 to 629.7 mm. Optiland 0.7.1.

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
    1: (14.0, 2.424, 1.0, 1.0, 85.232),
    2: (14.0, 43.53, 20.0, 20.45, 5.676),
    3: (14.0, 83.838, 1.0, 1.157, 3.66),
}


def rows(d14, d17, d18, d21):
    """Radius, thickness, index."""
    return [
        (INF, 80.688, None),  # 1
        (39.2015, 6.8, 1.497),
        (-20.0397, 2.25, 1.72047),
        (-55.7616, 0.5, None),
        (27.6094, 6.3, 1.72342),  # 5
        (-27.6091, 1.95, 1.6134),
        (16.4468, 51.815, None),
        (INF, 13.547, None),
        (110.25, 1.8, 1.58913),
        (17.1167, 5.0, 1.51742),  # 10
        (-37.8129, 0.5, None),
        (110.23, 3.5, 1.80518),
        (-45.0035, 2.0, 1.738),
        (50.9481, d14, None),
        (45.5048, 1.8, 1.74),  # 15
        (18.7325, 4.024, 1.56883),
        (-36.6004, d17, None),
        (INF, d18, None),
        (36.6004, 4.024, 1.56883),
        (-18.7324, 1.8, 1.74),  # 20
        (-45.5048, d21, None),
        (-17.2629, 1.1, 1.741),
        (41.6569, 2.601, None),
        (15.4354, 2.8, 1.834),
        (-10.4843, 1.1, 1.741),  # 25
        (12.3165, 1.3, None),
        (97.1448, 1.1, 1.72047),
        (17.7228, 2.5, 1.48749),
        (-14.0024, 44.908, None),
        (INF, -0.11481, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9383566B2/table-3")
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
