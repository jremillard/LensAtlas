"""US11480776B2/example-2: zoom lens, 14 elements, 8.1 to 15.07 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, d8, d10, d20, d27
    1: (8.1, 4.1, 3.88, 17.92, 7.77, 13.13),
    2: (11.97, 4.1, 3.84, 6.25, 4.16, 24.44),
    3: (15.07, 4.1, 3.41, 1.7, 3.54, 31.63),
}


def rows(d8, d10, d20, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (69.371, 2.5, (1.76385, 48.5)),  # 1
        (14.745, 14.38, None),
        (263.184, 1.35, (1.53775, 74.7)),
        (20.476, 5.83, None),
        (-39.045, 1.2, (1.59282, 68.6)),  # 5
        (33.526, 0.24, None),
        (26.797, 6.12, (1.85025, 30.1)),
        (-37.028, d8, None),
        (-25.901, 1.3, (1.91082, 35.3)),
        (-122.028, d10, None),  # 10
        (INF, 1.0, None),
        (24.286, 2.5, (1.48749, 70.2)),
        (-95.78, 0.2, None),
        (20.038, 1.0, (1.95375, 32.3)),
        (11.039, 3.62, (1.51742, 52.4)),  # 15
        (231.303, 2.5, None),
        (INF, 6.09, None),  # 17: stop
        (1764.677, 0.9, (1.673, 38.3)),
        (15.325, 3.96, (1.76385, 48.5)),
        (-112.119, d20, None),  # 20
        (53.37, 3.77, (1.437, 95.1)),
        (-76.916, 0.3, None),
        (-276.683, 6.34, (1.437, 95.1)),
        (-16.095, 1.2, (1.883, 40.8)),
        (-21.73, 0.94, None),  # 25
        (-17.489, 1.4, (1.883, 40.8)),
        (-24.438, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11480776B2/example-2")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
