"""Zoom lens, 12 elements, 82.195 to 196 mm, f/4.64 to 5.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d9, d18, d22
    1: (3.02744, 2.66182, 24.14781, 24.09037, 41.791147),
    2: (40.55186, 8.23079, 3.01538, 2.12941, 79.316163),
}


def rows(d4, d7, d9, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (62.7137, 2.2, 1.860741),  # 1
        (42.873, 1.2, None),
        (44.9698, 6.2, 1.60311),
        (-291.1748, d4, None),
        (-43.7931, 1.4, 1.772789),  # 5
        (141.7791, 2.6, 1.804581),
        (-76.2257, d7, None),
        (-149.6697, 1.5, 1.64),
        (73.7365, d9, None),
        (INF, 1.6, None),  # 10
        (-116.9996, 2.5, 1.748099),
        (-40.8348, 0.5, None),
        (93.9323, 2.5, 1.5168),
        (-87.2012, 1.0, 1.749501),
        (-808.5178, 0.5, None),  # 15
        (68.4515, 3.8, 1.5168),
        (-39.8429, 1.5, 1.860741),
        (-84.6755, d18, None),
        (1176.0839, 2.5, 1.784721),
        (-52.3781, 2.4, None),  # 20
        (-57.78, 1.5, 1.787971),
        (38.5397, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5841588A/embodiment-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
