"""Camera lens for very faint light (living animals, bioluminescence), demagnification 7.5x. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 21
EPD = 1.0  # no value depends on it
DISTANCE = 381.34  # of the object

POSITIONS = {  # d30
    1: (10.11238,),
}


def rows(d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (INF, 6.0, 1.5168),  # 1
        (INF, 51.69, None),
        (-581.35, 11.0, 1.7847),
        (-408.1, 0.01, 1.52),
        (-408.1, 8.0, 1.5168),  # 5
        (1317.0, 8.0, None),
        (193.97, 18.0, 1.651),
        (-976.6, 0.5, None),
        (87.09, 16.0, 1.6511),
        (389.2, 0.5, None),  # 10
        (51.4, 11.22, 1.4875),
        (37.0, 23.44, None),
        (-55.3, 3.5, 1.7847),
        (56.14, 0.01, 1.52),
        (56.14, 21.0, 1.744),  # 15
        (-89.43, 2.0, None),
        (INF, 4.0, 1.5168),
        (INF, 2.0, None),
        (INF, 4.0, None),
        (INF, 11.317, None),  # 20
        (INF, 4.52, None),
        (INF, 1.5, None),
        (166.19, 14.0, 1.744),
        (-112.47, 0.5, None),
        (45.19, 32.0, 1.744),  # 25
        (-62.74, 0.01, 1.52),
        (-62.74, 3.37, 1.7847),
        (50.59, 5.54, None),
        (INF, 3.175, 1.4585),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6754008B1/demagnification-7-5")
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
