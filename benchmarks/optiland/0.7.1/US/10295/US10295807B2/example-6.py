"""US10295807B2/example-6: zoom lens, 14 elements, 12.746 to 734.831 mm, f/3.9 to 7.45. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, d7, d13, d18
    1: (12.746, 3.9, 8.232, 197.009, 4.02),
    2: (80.494, 3.89, 95.653, 89.986, 23.622),
    3: (734.831, 7.45, 129.445, 3.371, 76.446),
}


def rows(d7, d13, d18):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (162.83295, 2.52, (1.5168, 64.2)),  # 1
        (97.03196, 18.237, (1.497, 81.54)),
        (-320.11075, 0.1, None),
        (120.70708, 11.938, (1.497, 81.54)),
        (INF, 1.669, None),  # 5
        (-715.57927, 4.0, (1.72342, 37.95)),
        (249.37292, d7, None),
        (3498.29151, 1.0, (2.00069, 25.46)),
        (21.68831, 4.483, (1.92286, 20.88)),
        (48.22412, 4.262, None),  # 10
        (-46.03674, 6.728, (1.95906, 17.47)),
        (-19.65817, 1.02, (1.90366, 31.31)),
        (-454.92022, d13, None),
        (89.74452, 3.425, (1.618, 63.33)),
        (-106.98162, 0.1, None),  # 15
        (54.76088, 1.0, (1.90366, 31.31)),
        (28.5614, 4.535, (1.618, 63.33)),
        (684.86066, d18, None),
        (INF, 5.444, None),  # 19: stop
        (-48.94954, 1.096, (1.5168, 64.2)),  # 20
        (-112.20951, 32.772, None),
        (90.78467, 2.327, (1.5168, 64.2)),
        (-46.73242, 1.337, None),
        (16.21666, 1.856, (1.83481, 42.72)),
        (12.24512, 20.0, None),  # 25
        (INF, 1.5, (1.5168, 64.2)),
        (INF, 11.75, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10295807B2/example-6")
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
