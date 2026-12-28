"""US7199938B2/embodiment-2: microscope objective, 14 elements, 3 mm, NA 1.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 8.88

ROWS = [  # radius, thickness, index
    (13.483, 2.9042, 1.738),  # 1
    (-16.6902, 5.8611, 1.603),
    (5.2834, 4.6577, None),
    (-5.8307, 1.0, 1.673),
    (8.0837, 4.663, 1.603),  # 5
    (-9.7467, 0.6, None),
    (120.5347, 1.6894, 1.43875),
    (-16.728, 0.2, None),
    (38.7752, 1.0, 1.63775),
    (6.9608, 6.5836, 1.43875),  # 10
    (-10.7554, 1.0, 1.61336),
    (-20.1407, 0.2, None),
    (9.5708, 5.4381, 1.43875),
    (-63.6424, 1.0, 1.673),
    (6.8647, 5.8013, 1.497),  # 15
    (-14.6612, 0.2, None),
    (11.8564, 1.8, 1.755),
    (INF, 0.1, None),
    (2.6321, 2.6875, 1.804),
    (3.0948, 0.8, 1.51633),  # 20
    (INF, 0.15, 1.51548),
    (INF, 0.17, 1.521),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7199938B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """From the last surface before the image plane."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
out["bf"] = paraxial_focus(lens)
out["fg1"] = value(build(ROWS[18:20]).paraxial.f2())
out["fg2"] = value(build(ROWS[16:18]).paraxial.f2())
out["fg3"] = value(build(ROWS[6:16]).paraxial.f2())
out["fg4"] = value(build(ROWS[3:6]).paraxial.f2())
out["fg5"] = value(build(ROWS[0:3]).paraxial.f2())
print(json.dumps(out))
