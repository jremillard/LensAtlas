"""US7158315B2/table-3: zoom lens, 17 elements, 71.4 to 294 mm, f/4 to 5.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d6, d13, d21, d32
    1: (71.4, 4.0, 1.5, 29.37034, 13.27877, 40.000016),
    2: (134.9, 4.4, 34.04735, 18.20055, 12.96969, 47.68717),
    3: (294.0, 5.87, 50.1931, 1.0, 12.95602, 74.998472),
}


def rows(d6, d13, d21, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (14220.551, 2.7079, (1.51633, 64.14)),  # 1
        (-321.5792, 15.80731, None),
        (69.9601, 1.8, (1.800999, 34.97)),
        (46.3766, 0.2, None),
        (45.9671, 11.3706, (1.496999, 81.54)),  # 5
        (-419.6274, d6, None),
        (-579.1168, 1.4, (1.804, 46.57)),
        (63.8363, 3.4452, None),
        (-52.7313, 1.4, (1.743198, 49.34)),
        (48.3987, 4.2542, (1.84666, 23.78)),  # 10
        (-107.9428, 0.8861, None),
        (-61.0721, 1.4, (1.804, 46.57)),
        (-623.8156, d13, None),
        (INF, 1.0, None),  # 14: stop
        (166.9626, 3.9296, (1.639999, 60.08)),  # 15
        (-58.2127, 0.2, None),
        (57.0867, 5.4967, (1.496999, 81.54)),
        (-46.6872, 1.4, (1.800999, 34.97)),
        (1396.9076, 0.2, None),
        (34.3256, 3.4395, (1.58913, 61.13)),  # 20
        (91.8543, d21, None),
        (203.1166, 1.4, (1.84666, 23.78)),
        (40.7958, 3.2583, (1.522494, 59.84)),
        (-258.7153, 7.3113, None),
        (302.9723, 3.0588, (1.740769, 27.79)),  # 25
        (-35.3253, 0.2, None),
        (-36.4959, 1.4, (1.804, 46.57)),
        (40.5142, 4.903, None),
        (51.7471, 3.3861, (1.647689, 33.79)),
        (-82.2838, 9.1961, None),  # 30
        (-22.3825, 1.4, (1.804, 46.57)),
        (-41.2791, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7158315B2/table-3")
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
