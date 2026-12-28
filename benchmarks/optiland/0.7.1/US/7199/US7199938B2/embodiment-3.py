"""US7199938B2/embodiment-3: microscope objective, 15 elements, 3 mm, NA 1.48. Optiland 0.7.1.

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
    (11.2491, 2.8326, 1.738),  # 1
    (-13.7835, 2.79, 1.603),
    (4.7658, 4.095, None),
    (-8.9722, 1.0, 1.61336),
    (101.6701, 5.1442, 1.43875),  # 5
    (-9.0969, 0.2, None),
    (18.7213, 3.2446, 1.43875),
    (-12.6163, 1.1, 1.673),
    (INF, 0.2, None),
    (24.7148, 5.9316, 1.43875),  # 10
    (-7.1356, 1.0, 1.63775),
    (-18.379, 0.3, None),
    (46.6847, 3.1351, 1.43875),
    (-12.3589, 1.0, 1.673),
    (14.8866, 6.3968, 1.43875),  # 15
    (-10.853, 0.1, None),
    (21.9219, 4.2475, 1.43875),
    (-31.2166, 0.2, None),
    (7.3349, 1.9, 1.56907),
    (14.6318, 0.14, None),  # 20
    (2.8215, 3.13, 1.7725),
    (3.0558, 0.7, 1.51633),
    (INF, 0.15, 1.51548),
    (INF, 0.17, 1.521),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7199938B2/embodiment-3")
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
out["fg1"] = value(build(ROWS[20:22]).paraxial.f2())
out["fg2"] = value(build(ROWS[16:20]).paraxial.f2())
out["fg3"] = value(build(ROWS[6:16]).paraxial.f2())
out["fg4"] = value(build(ROWS[3:6]).paraxial.f2())
out["fg5"] = value(build(ROWS[0:3]).paraxial.f2())
print(json.dumps(out))
