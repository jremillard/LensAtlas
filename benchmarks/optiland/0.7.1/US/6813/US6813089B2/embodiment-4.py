"""Television camera extender 1.5x, 7 elements with 2 glass blocks, embodiment 4. Optiland 0.7.1.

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
DISTANCE = -40.0266  # of the object

POSITIONS = {  # d16
    1: (10.43717,),
}


def rows(d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (INF, 3.3, None),  # 1
        (69.477, 2.0, 1.88299),
        (29.995, 4.08, None),
        (139.669, 2.0, 1.88299),
        (19.793, 5.91, 1.80517),  # 5
        (195.899, 6.77, None),
        (-40.425, 1.5, 1.834),
        (200.508, 7.87, None),
        (136.576, 5.04, 1.788),
        (-69.407, 0.2, None),  # 10
        (38.415, 10.36, 1.48749),
        (-49.943, 2.0, 1.80809),
        (-96.262, 0.0, None),
        (INF, 33.0, 1.58266),
        (INF, 13.2, 1.51632),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6813089B2/embodiment-4")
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
