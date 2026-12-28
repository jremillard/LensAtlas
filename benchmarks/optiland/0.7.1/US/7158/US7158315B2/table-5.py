"""US7158315B2/table-5: zoom lens, 16 elements, 71.5 to 294 mm, f/4.43 to 5.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d10, d18, d29
    1: (71.5, 4.43, 1.55195, 34.15302, 18.78991, 43.00002),
    2: (134.9, 4.78, 36.01475, 21.90257, 19.40071, 49.923243),
    3: (294.0, 5.83, 55.38418, 1.0, 22.1107, 69.000391),
}


def rows(d5, d10, d18, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (106.9922, 1.4, (1.698947, 30.13)),  # 1
        (63.9533, 8.569, (1.496999, 81.54)),
        (-244.971, 0.2, None),
        (126.9321, 2.8438, (1.693501, 53.2)),
        (216.9031, d5, None),  # 5
        (-811.4085, 3.2995, (1.84666, 23.78)),
        (-45.9839, 1.0, (1.639999, 60.08)),
        (53.9629, 3.6848, None),
        (-41.3222, 1.0, (1.804, 46.57)),
        (403.6997, d10, None),  # 10
        (117.036, 3.4927, (1.804, 46.57)),
        (-100.5857, 1.5, None),
        (INF, 1.048, None),  # 13: stop
        (52.7514, 5.2513, (1.496999, 81.54)),
        (-62.0004, 1.0, (1.800999, 34.97)),  # 15
        (-445.4607, 0.2, None),
        (37.5205, 2.9883, (1.496999, 81.54)),
        (74.7018, d18, None),
        (52.6572, 1.4, (1.84666, 23.78)),
        (16.3065, 4.5499, (1.548141, 45.78)),  # 20
        (76.4617, 12.6826, None),
        (-126.2398, 3.9806, (1.72825, 28.46)),
        (-20.5284, 0.2, None),
        (-20.6563, 1.4, (1.804, 46.57)),
        (46.6744, 4.604, None),  # 25
        (2036.2018, 2.3561, (1.721507, 29.23)),
        (-113.7498, 0.2, None),
        (47.0423, 3.6545, (1.800999, 34.97)),
        (343.939, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7158315B2/table-5")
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
