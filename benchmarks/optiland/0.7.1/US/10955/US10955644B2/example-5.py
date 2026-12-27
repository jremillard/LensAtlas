"""US10955644B2/example-5: zoom lens, 24 elements, 154.31 to 494.21 mm, f/5.14 to 5.8. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d5, d10, d22, d25, d28
    1: (154.31, 5.14, 4.42, 73.73, 9.51, 21.68, 8.28),
    2: (272.32, 5.4, 43.27, 34.88, 14.25, 11.54, 13.69),
    3: (494.21, 5.8, 76.65, 1.5, 3.0, 22.73, 13.74),
}


def rows(d5, d10, d22, d25, d28):
    """Surfaces 1 to 40: radius, thickness, (index, Abbe number)."""
    return [
        (121.937, 12.04, (1.48749, 70.23)),  # 1
        (4843.755, 0.2, None),
        (109.453, 3.6, (1.8919, 37.13)),
        (69.557, 15.44, (1.43875, 94.66)),
        (831.754, d5, None),  # 5
        (-4710.631, 2.5, (1.60311, 60.64)),
        (42.093, 7.41, (1.85478, 24.8)),
        (64.369, 5.1, None),
        (-96.124, 1.8, (1.59349, 67)),
        (226.742, d10, None),  # 10
        (61.941, 7.76, (1.66672, 48.32)),
        (-330.617, 0.5, None),
        (66.371, 7.61, (1.43875, 94.66)),
        (-131.03, 2.97, (1.71999, 50.23)),
        (139.786, 14.08, None),  # 15
        (INF, 4.12, None),  # 16: stop
        (101.276, 2.0, (2.00069, 25.46)),
        (30.095, 10.41, (1.497, 81.54)),
        (-38.764, 3.36, (1.755, 52.32)),
        (-98.304, 0.3, None),  # 20
        (42.591, 4.5, (1.8, 29.84)),
        (407.724, d22, None),
        (430.483, 1.0, (1.788, 47.37)),
        (37.215, 2.01, (1.8081, 22.76)),
        (53.453, d25, None),  # 25
        (66.799, 2.0, (1.6134, 44.27)),
        (619.28, 1.0, (1.804, 46.58)),
        (30.01, d28, None),
        (-608.775, 3.5, (1.497, 81.54)),
        (-40.883, 3.0, None),  # 30
        (64.57, 3.0, (1.72825, 28.46)),
        (-40.835, 1.0, (1.72916, 54.68)),
        (28.719, 4.84, None),
        (-136.761, 1.0, (1.83481, 42.73)),
        (56.033, 5.62, None),  # 35
        (41.844, 4.5, (1.61772, 49.81)),
        (-1319.16, 8.02, None),
        (56.686, 4.5, (1.84666, 23.78)),
        (-43.002, 1.5, (1.94595, 17.98)),
        (460.012, 33.03, None),  # 40
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10955644B2/example-5")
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
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
