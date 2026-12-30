"""Macro lens, f/2.8, 12 elements, to life size, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d7, d12, d13, d18, d22
    1: (INF, 1.93447, 8.89367, 21.84553, 0.6946, 41.44366),
    2: (100.732, 5.177822, 5.650107, 9.013635, 9.27902, 45.68788),
    3: (52.219, 9.496911, 1.331522, 0.461018, 22.07905, 41.45105),
}


def rows(d7, d12, d13, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (66.50498, 2.0, 1.806098),  # 1
        (23.71183, 9.83233, None),
        (94.52845, 4.0, 1.806098),
        (-59.83555, 0.15, None),
        (25.98714, 3.5, 1.696797),  # 5
        (-3741.26955, 1.85, 1.84666),
        (64.68535, d7, None),
        (16401.70439, 1.4, 1.834807),
        (24.14979, 3.72463, None),
        (-26.17439, 1.4, 1.603112),  # 10
        (29.02264, 6.5, 1.785896),
        (-27.53037, d12, None),
        (INF, d13, None),
        (295.43121, 3.0, 1.603112),
        (-44.27573, 0.15003, None),  # 15
        (52.38671, 5.0, 1.603112),
        (-40.74572, 1.8, 1.84666),
        (1303.01099, d18, None),
        (77.63608, 1.5, 1.719995),
        (25.91181, 2.12469, None),  # 20
        (27.39389, 3.0, 1.717362),
        (39.60108, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6891684B2/embodiment-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
