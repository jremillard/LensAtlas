"""US6962447B2/embodiment-1: eyepiece, 3 elements, 47.62 to 60.75 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d6, d8
    1: (47.62, None, 1, 4.073, 27.5606),
    2: (50, None, 1.655, 3.417, 29.8109),
    3: (60.75, None, 4.073, 1, 39.9094),
}


def rows(d4, d6, d8):
    """Surfaces 1 to 8: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 82.4, (1.51633, 64.14)),  # 1: stop
        (INF, 9.0, None),
        (69.592, 4.95, (1.62041, 60.29)),
        (-48.494, d4, None),
        (21.408, 5.07, (1.7725, 49.6)),  # 5
        (51.041, d6, None),
        (-436.87, 1.5, (1.80518, 25.42)),
        (21.601, d8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US6962447B2/embodiment-1")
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


# Where the F-number is not given, 4 is used. No result depends on it.
out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / (f_number or 4))
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
