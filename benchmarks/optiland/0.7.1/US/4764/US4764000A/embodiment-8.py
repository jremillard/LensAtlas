"""US4764000A/embodiment-8: camera lens, 8 elements, 100 mm, f/2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 100 / 2.83

ROWS = [  # radius, thickness, (index, Abbe number)
    (-526.906, 3.2, (1.51823, 58.96)),  # 1
    (-112.249, 0.15, None),
    (38.629, 5.0, (1.691, 54.75)),
    (144.829, 0.15, None),
    (26.209, 5.5, (1.691, 54.75)),  # 5
    (74.864, 0.33, None),
    (93.593, 2.5, (1.74, 31.72)),
    (19.714, 5.0, None),
    (212.931, 2.5, (1.6968, 56.47)),
    (51.495, 3.85, None),  # 10
    (INF, 4.85, None),  # 11: stop
    (-25.443, 3.38, (1.834, 37.05)),
    (-26.167, 24.0, None),
    (-27.741, 2.8, (1.80741, 31.59)),
    (-33.723, 0.15, None),  # 15
    (133.487, 4.0, (1.58913, 61.11)),
    (-80.018, 43.153, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4764000A/embodiment-8")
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


lens = build()
out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
