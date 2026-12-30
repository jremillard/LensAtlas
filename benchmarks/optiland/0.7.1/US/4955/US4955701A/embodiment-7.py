"""Color-corrected copying lens (apochromat), 6 elements, 100 mm, f/9, magnification 2, f/9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 135.719  # of the object

ROWS = [  # radius, thickness, index
    (28.47, 6.3, 1.717),  # 1
    (-51.778, 0.22, None),
    (-47.878, 1.3, 1.65412),
    (23.412, 0.31, None),
    (37.264, 1.45, 1.744),  # 5
    (53.532, 10.0, None),
    (-29.112, 2.18, 1.744),
    (-19.422, 0.33, None),
    (-16.768, 2.0, 1.65412),
    (284.461, 0.24, None),  # 10
    (288.497, 4.42, 1.717),
    (-25.773, 286.8854, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4955701A/embodiment-7")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
