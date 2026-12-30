"""Wide-angle lens, 10 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d19
    1: (INF, 46.745, 179.14908),
    2: (975.537959, 35.047, 190.847311),
}


def rows(d4, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (438.335, 24.397, 1.5168),  # 1
        (1229.755, 0.586, None),
        (124.948, 9.759, 1.618),
        (65.468, d4, None),
        (152.654, 6.343, 1.6968),  # 5
        (59.188, 19.518, None),
        (INF, 19.518, 1.683),
        (-574.053, 1.61, None),
        (215.886, 5.855, 1.7856),
        (71.298, 8.149, None),  # 10
        (105.621, 48.794, 1.834),
        (-139.318, 15.761, None),
        (-710.544, 19.518, 1.84666),
        (199.316, 8.783, None),
        (-630.648, 13.175, 1.618),  # 15
        (-86.273, 0.586, None),
        (544.965, 7.319, 1.834),
        (100.297, 30.741, 1.51728),
        (-126.602, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4759619A/embodiment-5")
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
out["m_2"] = abs(magnification(lens))
print(json.dumps(out))
