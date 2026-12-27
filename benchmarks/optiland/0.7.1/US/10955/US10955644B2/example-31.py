"""US10955644B2/example-31: zoom lens, 21 elements, 149.55 to 388.53 mm, f/4.54 to 4.55. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, d5, d10, d17, d21, d23
    1: (149.55, 4.54, 30.45, 63.94, 2.5, 7.44, 22.22),
    2: (241.57, 4.55, 52.79, 34.45, 9.64, 6.02, 23.64),
    3: (388.53, 4.55, 60.62, 2.5, 33.76, 1.79, 27.87),
}


def rows(d5, d10, d17, d21, d23):
    """Surfaces 1 to 36: radius, thickness, (index, Abbe number)."""
    return [
        (157.785, 10.75, (1.48749, 70.23)),  # 1
        (-1520.233, 8.55, None),
        (132.43, 3.0, (1.62588, 35.7)),
        (70.544, 13.46, (1.43875, 94.66)),
        (2517.592, d5, None),  # 5
        (-499.841, 1.8, (1.497, 81.54)),
        (43.071, 5.19, (1.84666, 23.78)),
        (62.906, 8.83, None),
        (-111.079, 1.55, (1.72916, 54.67)),
        (189.183, d10, None),  # 10
        (180.743, 5.64, (1.497, 81.54)),
        (-165.241, 1.85, None),
        (56.446, 6.41, (1.497, 81.54)),
        (284.308, 12.77, None),
        (71.737, 1.5, (1.881, 40.14)),  # 15
        (33.95, 8.02, (1.497, 81.54)),
        (613.86, d17, None),
        (INF, 15.87, None),  # 18: stop
        (43.309, 4.98, (1.59349, 67)),
        (-62.592, 1.1, (1.90043, 37.37)),  # 20
        (-292.344, d21, None),
        (-350.136, 1.0, (1.755, 52.32)),
        (41.322, d23, None),
        (-70.029, 2.34, (1.84666, 23.78)),
        (-26.817, 0.8, (1.497, 81.54)),  # 25
        (42.362, 3.58, None),
        (-64.498, 0.8, (1.85025, 30.05)),
        (112.207, 4.19, None),
        (146.095, 3.5, (1.61772, 49.81)),
        (-37.067, 0.3, None),  # 30
        (50.602, 4.2, (1.48749, 70.23)),
        (1106.912, 1.0, (2.001, 29.13)),
        (951.737, 24.44, None),
        (47.325, 4.07, (1.5927, 35.31)),
        (-82.015, 1.2, (2.001, 29.13)),  # 35
        (124.049, 29.09, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10955644B2/example-31")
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
