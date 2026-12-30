"""Zoom projector lens 28.77 to 34.39 mm F/1.6, embodiment 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.55  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d15
    1: (24.72, 3.59, 2.62),
    2: (15.62, 7.85, 2.06),
    3: (7.48, 12.03, 1.58),
}


def rows(d6, d12, d15):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (84.827, 3.5, 1.81028),  # 1
        (535.92, 0.1, None),
        (56.281, 2.3, 1.51805),
        (33.298, 4.74, None),
        (189.847, 2.0, 1.51805),  # 5
        (46.931, d6, None),
        (-59.236, 1.3, 1.70384),
        (306.917, 0.12, None),
        (436.589, 2.5, 1.83897),
        (-77.033, 0.2, None),  # 10
        (70.197, 2.5, 1.78968),
        (-233.799, d12, None),
        (-32.828, 1.3, 1.60524),
        (17.707, 4.0, 1.81185),
        (52.714, d15, None),  # 15
        (84.92, 1.5, 1.70384),
        (48.989, 1.37, None),
        (-650.383, 3.0, 1.69948),
        (-30.728, 0.2, None),
        (-131.797, 1.2, 1.65174),  # 20
        (36.173, 3.0, 1.80768),
        (1491.47, 5.39, None),
        (-17.595, 1.4, 1.70384),
        (65.52, 8.0, 1.48898),
        (-22.298, 0.15, None),  # 25
        (136.588, 6.0, 1.72305),
        (-41.622, 0.5, None),
        (53.522, 4.5, 1.60524),
        (INF, 2.0, None),
        (INF, 26.0, 1.51805),  # 30
        (INF, 23.3, 1.81185),
        (INF, 7.313021, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6989939B2/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
