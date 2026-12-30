"""Camera lens, 11 elements, 51 mm, f/1.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d17, d22
    1: (INF, 5.57, 0.5, 35.19),
    2: (525.4, 5.55, 2.09, 39.41),
    3: (112.95, 5.18, 8.17, 59.67),
}


def rows(d8, d17, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (-37.956, 1.52, 1.64769),  # 1
        (-83.532, 1.0, None),
        (-534.319, 4.08, 1.7725),
        (-51.466, 0.1, None),
        (42.553, 5.08, 1.72916),  # 5
        (-171439725.185, 0.1, None),
        (25.634, 2.8, 1.52249),
        (31.696, d8, None),
        (-296.224, 1.3, 1.59551),
        (20.553, 3.13, None),  # 10
        (INF, 3.08, None),
        (-21.557, 1.35, 1.58144),
        (102.583, 1.21, None),
        (-308.613, 4.5, 1.497),
        (-30.433, 0.3, None),  # 15
        (53.387, 4.51, 1.7725),
        (-61.253, d17, None),
        (116624.465, 1.38, 1.51742),
        (36.25, 1.94, None),
        (83.298, 1.2, 1.76182),  # 20
        (38.827, 4.19, 1.741),
        (-61.075, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6747817B2/example-3")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
