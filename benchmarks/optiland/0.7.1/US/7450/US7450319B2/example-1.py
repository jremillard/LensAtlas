"""US7450319B2/example-1: zoom lens, 12 elements, 40.9 to 146.7 mm, f/4.1 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, d3, d10, d22
    1: (40.9, 4.1, 2.31, 17.47, 28.43),
    2: (77.5, 4.8, 37.66, 10.74, 33.81),
    3: (146.7, 5.8, 48.35, 2.1, 54.53),
}


def rows(d3, d10, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (86.481, 4.99, (1.6031, 60.6)),  # 1
        (-108.395, 2.1, (1.8467, 23.8)),
        (-259.407, d3, None),
        (35.302, 1.29, (1.8052, 25.4)),
        (19.524, 4.38, None),  # 5
        (-56.707, 1.01, (1.5168, 64.2)),
        (20.158, 2.76, (1.8467, 23.8)),
        (226.009, 1.27, None),
        (-26.371, 1.0, (1.7725, 49.6)),
        (-229.62, d10, None),  # 10
        (INF, 1.2, None),  # 11: stop
        (69.845, 3.44, (1.4875, 70.2)),
        (-34.904, 0.15, None),
        (24.185, 4.99, (1.497, 81.5)),
        (-24.185, 1.18, (1.801, 35)),  # 15
        (-482.892, 13.9, None),
        (-41.202, 2.01, (1.575, 41.5)),
        (-22.237, 0.3, None),
        (97.144, 1.84, (1.5168, 64.2)),
        (-97.144, 6.83, None),  # 20
        (-16.722, 0.94, (1.7725, 49.6)),
        (-40.266, d22, None),
        (INF, 4.63, (1.5163, 64.1)),
        (INF, 2.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7450319B2/example-1")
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
