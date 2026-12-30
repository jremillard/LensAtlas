"""Television camera extender 1.22x, 7 elements with 2 glass blocks, embodiment 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it
DISTANCE = -40.0618  # of the object

POSITIONS = {  # d16
    1: (10.50957,),
}


def rows(d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (INF, 3.3, None),  # 1
        (207.248, 2.0, 1.834),
        (27.134, 5.55, None),
        (-84.605, 2.0, 1.88299),
        (23.987, 6.58, 1.80517),  # 5
        (-53.794, 6.7, None),
        (-33.963, 1.5, 1.834),
        (3566.264, 2.02, None),
        (86.802, 7.02, 1.816),
        (-42.929, 0.2, None),  # 10
        (39.895, 11.45, 1.48749),
        (-36.005, 2.0, 1.80809),
        (-95.363, 0.0, None),
        (INF, 33.0, 1.58266),
        (INF, 13.2, 1.51632),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6813089B2/embodiment-5")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["m"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
