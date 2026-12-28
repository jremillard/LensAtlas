"""US2959100A/example-2: camera lens, 6 elements, 100 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 100 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (350, 4.0, (1.51812, 65.2)),  # 1
    (78.9, 30.0, None),
    (INF, 7.0, (1.62536, 35.6)),
    (-400, 17.0, None),
    (110.36, 7.0, (1.744, 44.9)),  # 5
    (-590, 0.2, None),
    (62.7, 7.0, (1.69347, 53.5)),
    (140, 2.268, None),
    (INF, 9.032, None),  # 9: stop
    (-95.4, 5.5, (1.69895, 30)),  # 10
    (53.06, 13.0, None),
    (375, 10.0, (1.6516, 58.5)),
    (-49.984, 102.209, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2959100A/example-2")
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
