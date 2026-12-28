"""US3560079A/example-1: camera lens, 7 elements, 1 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1 / 1.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.7655, 0.126, (1.66446, 35.9)),  # 1
    (2.5053, 0.0019, None),
    (0.5736, 0.1686, (1.6935, 53.4)),
    (12.4041, 0.0329, (1.64831, 33.8)),
    (0.324, 0.1564, None),  # 5
    (INF, 0.1692, None),  # 6: stop
    (-0.2892, 0.0407, (1.69895, 30.1)),
    (-3.876, 0.1647, (1.713, 53.9)),
    (-0.4535, 0.0039, None),
    (-2.3256, 0.0833, (1.6779, 55.5)),  # 10
    (-0.6357, 0.0019, None),
    (1.5504, 0.062, (1.713, 53.9)),
    (-16.8774, 0.75, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3560079A/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
