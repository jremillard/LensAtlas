"""Mirror lens for image intensifiers, 460 mm, F/1.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (831.43598, 43.5102, 1.62041),  # 1
    (-1030.62024, 57.912, None),
    (-910.40204, 23.4696, 1.6131),
    (5421.12962, 191.1096, None),
    (-547.80434, 20.6502, 1.53113),  # 5
    (-931.8752, -20.6502, "mirror"),
    (-547.80434, -200.3552, None),
    (-8439.24398, 133.4008, "mirror"),
    (241.98072, 20.6248, 1.62096),
    (148.6916, 19.6342, 1.61484),  # 10
    (186.7281, 4.5974, None),
    (137.80008, 30.4292, 1.62041),
    (1697.04258, 27.4066, None),
    (INF, 3.175, 1.5168),
    (INF, 6.0452, None),  # 15
    (INF, 3.175, 1.5168),
    (INF, 1.309166, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4128305A/example-1")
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
out["f"] = focal_length(lens)
print(json.dumps(out))
