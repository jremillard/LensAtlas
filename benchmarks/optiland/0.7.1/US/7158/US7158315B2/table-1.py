"""US7158315B2/table-1: zoom lens, 17 elements, 71.4 to 294 mm, f/3.98 to 5.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d20, d30
    1: (71.4, 3.98, 1.5, 26.95417, 15.26706, 45.821429),
    2: (135.2, 4.42, 30.16863, 16.63929, 15.23225, 54.270281),
    3: (294.0, 5.83, 45.04078, 1.0, 16.01169, 80.821503),
}


def rows(d5, d12, d20, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (401.1292, 3.432, (1.51633, 64.14)),  # 1
        (-401.1292, 13.96876, None),
        (73.712, 1.8, (1.72825, 28.46)),
        (49.4588, 9.2239, (1.496999, 81.54)),
        (-634.7712, d5, None),  # 5
        (-569.6277, 1.4, (1.804, 46.57)),
        (65.813, 2.947, None),
        (-66.3802, 1.4, (1.743198, 49.34)),
        (37.4535, 4.4348, (1.84666, 23.78)),
        (-157.1502, 1.2424, None),  # 10
        (-56.4033, 1.4, (1.804, 46.57)),
        (457.6562, d12, None),
        (INF, 1.0, None),  # 13: stop
        (174.8883, 4.0762, (1.639999, 60.08)),
        (-54.3627, 0.2, None),  # 15
        (52.6528, 6.0766, (1.496999, 81.54)),
        (-40.7675, 1.4, (1.800999, 34.97)),
        (1440.7843, 0.2, None),
        (33.5705, 3.5534, (1.58913, 61.13)),
        (93.9894, d20, None),  # 20
        (479.6438, 1.4, (1.84666, 23.78)),
        (43.7293, 4.5629, (1.522494, 59.84)),
        (-51.1261, 3.0, None),
        (1129.8061, 3.6174, (1.721507, 29.23)),
        (-22.8122, 1.4, (1.717004, 47.93)),  # 25
        (29.6916, 4.4859, None),
        (35.911, 3.4607, (1.647689, 33.79)),
        (-167.9338, 4.3753, None),
        (-22.4279, 1.4, (1.804, 46.57)),
        (-45.1019, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7158315B2/table-1")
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
