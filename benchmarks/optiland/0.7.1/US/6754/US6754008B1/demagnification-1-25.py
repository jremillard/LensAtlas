"""Camera lens for very faint light (living animals, bioluminescence), demagnification 1.25x. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 23
EPD = 1.0  # no value depends on it
DISTANCE = 28.73  # of the object

POSITIONS = {  # d32
    1: (10.48456,),
}


def rows(d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (INF, 6.0, 1.5168),  # 1
        (INF, 15.45, None),
        (-227.53, 23.34, 1.6511),
        (-62.74, 0.5, None),
        (-193.97, 5.0, 1.7847),  # 5
        (171.2, 0.01, 1.52),
        (171.2, 29.4, 1.6511),
        (-101.28, 5.0, None),
        (193.97, 18.0, 1.651),
        (-976.6, 0.5, None),  # 10
        (87.09, 16.0, 1.6511),
        (389.2, 0.5, None),
        (51.4, 11.22, 1.4875),
        (37.0, 23.44, None),
        (-55.3, 3.5, 1.7847),  # 15
        (56.14, 0.01, 1.52),
        (56.14, 21.0, 1.744),
        (-89.43, 2.0, None),
        (INF, 4.0, 1.5168),
        (INF, 2.0, None),  # 20
        (INF, 4.0, None),
        (INF, 11.317, None),
        (INF, 4.52, None),
        (INF, 1.5, None),
        (166.19, 14.0, 1.744),  # 25
        (-112.47, 0.5, None),
        (45.19, 32.0, 1.744),
        (-62.74, 0.01, 1.52),
        (-62.74, 3.37, 1.7847),
        (50.59, 5.54, None),  # 30
        (INF, 3.175, 1.4585),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6754008B1/demagnification-1-25")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["image"] = focus(lens)
out["demagnification"] = None  # this program cannot calculate it
print(json.dumps(out))
