"""US2338614A/example-1: camera lens, 4 elements, 100 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 100 / 4.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (33.2, 5.8, (1.744, 45.8)),  # 1
    (-133.7, 1.4, None),
    (-64.9, 1.5, (1.629, 35.3)),
    (38.6, 3.2, None),
    (INF, 2.0, None),  # 5: stop
    (-60.3, 1.5, (1.629, 35.3)),
    (48, 1.5, None),
    (77.8, 5.8, (1.744, 45.8)),
    (-39.8, 89.2, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2338614A/example-1")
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
