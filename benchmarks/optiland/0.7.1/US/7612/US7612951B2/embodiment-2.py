"""Zoom projection lens, 16 elements, 35.38 to 45.91 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d10, d12, d16, d19, d29, d37
    1: (17.174, 40.81, 3.985, 30.07, 7.581, 4.196, 0.5295643),
    2: (17.174, 25.716, 19.079, 20.351, 11.188, 10.308, 0.5300013),
    3: (17.174, 13.175, 31.62, 10.286, 16.21, 15.351, 0.5304653),
}


def rows(d8, d10, d12, d16, d19, d29, d37):
    """Surfaces 1 to 37: radius, thickness, index."""
    return [
        (99.18, 11.431, 1.58913),  # 1
        (11824.525, 1.851, None),
        (108.956, 4.196, 1.48749),
        (42.769, 12.004, None),
        (-2307.391, 2.9, 1.58913),  # 5
        (63.884, 11.679, None),
        (-57.327, 2.6, 1.72342),
        (281.604, d8, None),
        (-216.928, 10.0, 1.713),
        (-60.538, d10, None),  # 10
        (81.424, 6.3, 1.7433),
        (1059.311, d12, None),
        (-139.477, 2.2, 1.5168),
        (66.098, 0.01, 1.55),
        (66.098, 4.963, 1.834),  # 15
        (597.85, d16, None),
        (INF, 1.0, None),
        (66.298, 3.425, 1.497),
        (209.024, d19, None),
        (46.3, 6.522, 1.497),  # 20
        (-74.547, 0.233, None),
        (-123.878, 1.7, 1.64769),
        (36.075, 8.986, None),
        (-28.373, 1.9, 1.8061),
        (63.891, 0.01, 1.55),  # 25
        (63.891, 9.525, 1.618),
        (-39.913, 0.1, None),
        (136.466, 8.543, 1.497),
        (-69.653, d29, None),
        (248.66, 4.18, 1.497),  # 30
        (-280.599, 0.1, None),
        (100.092, 5.761, 1.78472),
        (-536.25, 20.0, None),
        (INF, 36.0, 1.56883),
        (INF, 4.0, None),  # 35
        (INF, 3.0, 1.48749),
        (INF, d37, None),  # 37
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US7612951B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
out["f_30_33"] = focal_length(build(table[29:33]))
print(json.dumps(out))
