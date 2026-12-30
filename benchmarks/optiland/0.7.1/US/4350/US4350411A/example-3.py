"""Transfer lens of a cockpit display, 10 elements, f/0.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-905.791, 4.83, 1.7847),  # 1
    (168.061, 24.071, None),
    (1054.997, 38.629, 1.717),
    (-156.684, 153.448, None),
    (868.056, 5.154, 1.7847),  # 5
    (227.555, 58.671, 1.62041),
    (-227.555, 0.685, None),
    (252.369, 6.196, 1.7847),
    (132.8, 55.381, 1.5168),
    (713.657, 0.685, None),  # 10
    (135.484, 40.165, 1.717),
    (258.938, 90.166, None),
    (258.938, 14.476, 1.7847),
    (512.981, 52.894, None),
    (-97.355, 6.58, 1.60562),  # 15
    (-158.573, 31.748, None),
    (-97.355, 7.293, 1.60562),
    (-158.573, 177.498, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4350411A/example-3")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
