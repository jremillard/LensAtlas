"""US8305692B2/embodiment-3: zoom lens, 14 elements, 61.5 to 52.054 mm, f/2.06 to 4.1. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15  # not given in the patent

POSITIONS = {  # focal length, F-number, object distance, d9, d14, d15, d20, d22, d25
    1: (61.5, 2.06, INF, 1.4753, 17.3917, 13.0541, 1.8367, 1.6322, 41.780182),
    2: (65.4478, 2.46, 334.384, 4.6241, 14.2429, 9.8539, 2.4671, 4.202, 41.780185),
    3: (52.0543, 4.1, 105.92, 17.4561, 1.4109, 1.5, 1.5247, 13.4983, 41.780329),
}


def rows(d9, d14, d15, d20, d22, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (768.0472, 2.7025, (1.84666, 23.8)),  # 1
        (-174.5025, 0.2, None),
        (127.4427, 3.4178, (1.7725, 49.6)),
        (-240.3804, 0.2, None),
        (47.3966, 6.4926, (1.497, 81.6)),  # 5
        (-59.7182, 1.2, (1.7552, 27.5)),
        (64.1599, 0.2, None),
        (34.5989, 4.1418, (1.497, 81.6)),
        (-405.6511, d9, None),
        (-143.0085, 1.2, (1.79952, 42.2)),  # 10
        (23.6776, 3.809, None),
        (-50.7368, 1.0, (1.5168, 64.2)),
        (28.2461, 3.4956, (1.84666, 23.8)),
        (330.4577, d14, None),
        (INF, d15, None),  # 15: stop
        (261.3541, 3.686, (1.7725, 49.6)),
        (-52.7176, 0.2, None),
        (56.5729, 4.6983, (1.7725, 49.6)),
        (-63.2645, 1.2, (1.76182, 26.5)),
        (36.4947, d20, None),  # 20
        (49.7242, 4.6009, (1.713, 53.9)),
        (-82.0371, d22, None),
        (-62.0861, 1.0, (1.60342, 38)),
        (35.0991, 2.8655, (1.84666, 23.8)),
        (89.9241, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US8305692B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, distance=distance)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
