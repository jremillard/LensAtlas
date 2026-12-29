"""US4452513A/embodiment-3: zoom lens, 15 elements, 200 to 400 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d11, d14, s14, d25
    1: (200, 4, 50.635, 56.297, 15.464, 13.964, 69.8286),
    2: (400, 4, 111.267, 3.155, 7.975, 6.475, 69.8279),
}


def rows(d5, d11, d14, s14, d25):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (239.867, 3.3, (1.75692, 31.7)),  # 1
        (140.839, 14.0, (1.49782, 82.3)),
        (-430, 0.2, None),
        (155, 7.0, (1.49782, 82.3)),
        (240.871, d5, None),  # 5
        (-366.2, 2.5, (1.78797, 47.5)),
        (143.2, 8.0, (1.7552, 27.6)),
        (-110.916, 2.2, (1.5168, 64.1)),
        (100.127, 7.5, None),
        (-117.97, 2.5, (1.80218, 44.7)),  # 10
        (-5626.023, d11, None),
        (184.117, 10.0, (1.49782, 82.3)),
        (-68.32, 1.9, (1.75692, 31.7)),
        (-123.6, s14, None),
        (INF, d14 - s14, None),  # 15: stop
        (70.18, 11.0, (1.49782, 82.3)),
        (-130.821, 10.0, None),
        (-96.159, 3.0, (1.78797, 47.5)),
        (-900.35, 0.6, None),
        (37, 6.5, (1.5168, 64.1)),  # 20
        (41.623, 66.0, None),
        (-26.71, 2.5, (1.77279, 49.4)),
        (-81.538, 0.1, None),
        (168, 2.0, (1.7335, 51.1)),
        (72, 6.5, (1.58144, 40.8)),  # 25
        (-55.442, d25, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US4452513A/embodiment-3")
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
