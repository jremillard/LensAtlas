"""Catadioptric objective for wafer inspection, NA 0.97, 4 mm field. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.266  # um
STOP = 12
EPD = 0.88  # no value depends on it

ROWS = [  # radius, thickness, index
    (-49.313195, 7.0, 1.499776),  # 1
    (-48.825209, 0.1, None),
    (75.954248, 5.5, 1.499776),
    (34.364908, 5.563965, None),
    (80.813499, 17.86713, 1.499776),  # 5
    (39.762098, 10.928315, None),
    (102.036933, 8.0, 1.499776),
    (-255.018249, 0.1, None),
    (29.518372, 21.076921, 1.499776),
    (2837.5, 1.775488, None),  # 10
    (INF, 0.0, None),
    (INF, 6.140712, None),
    (-43.892944, 39.00022, 1.499776),
    (-48.033761, 8.316604, None),
    (106.289831, 6.0, 1.499776),  # 15
    (-68.034207, 0.1, None),
    (34.18163, 4.5, 1.499776),
    (-10338.0, 12.0, None),
    (INF, 55.056163, None),
    (5404.7, 19.061584, 1.499776),  # 20
    (INF, -19.061584, "mirror"),
    (5404.7, -55.056163, None),
    (89.730011, 55.056163, "mirror"),
    (5404.7, 19.061584, 1.499776),
    (INF, 0.5, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7136159B2/table-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
