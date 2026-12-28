"""US7289274B1/embodiment-5: zoom lens, 18 elements, 51.5 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 22
EPD = 51.5 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (105.398, 2.3, (1.744, 44.8)),  # 1
    (56.082, 7.84, (1.48749, 70.2)),
    (180.272, 0.1, None),
    (66.104, 6.43, (1.497, 81.6)),
    (230.241, 15.23, None),  # 5
    (54.225, 2.0, (1.80518, 25.4)),
    (42.675, 1.05, None),
    (48.313, 8.82, (1.48749, 70.2)),
    (-1617.704, 2.3, None),
    (-181.711, 1.2, (1.804, 46.6)),  # 10
    (26.585, 4.85, None),
    (-50.615, 1.2, (1.48749, 70.2)),
    (30.138, 3.6, (1.84666, 23.8)),
    (311.871, 1.65, None),
    (-52.317, 1.1, (1.72916, 54.7)),  # 15
    (-100.273, 19.04, None),
    (174.749, 2.14, (1.7725, 49.6)),
    (-174.749, 1.06, None),
    (-4485.526, 4.73, (1.497, 81.6)),
    (-29.038, 1.1, (1.80518, 25.4)),  # 20
    (-49.755, 12.18, None),
    (INF, 1.0, None),  # 22: stop
    (73.832, 2.65, (1.7725, 49.6)),
    (743.114, 0.5, None),
    (22.109, 7.93, (1.497, 81.6)),  # 25
    (-105.602, 1.58, (1.65844, 50.9)),
    (24.579, 14.57, None),
    (120.433, 5.2, (1.60562, 43.7)),
    (-28.928, 3.0, None),
    (-22.288, 1.24, (1.801, 35)),  # 30
    (-67.039, 0.65, None),
    (95.907, 2.07, (1.48749, 70.2)),
    (3646.801, 39.7, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7289274B1/embodiment-5")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
