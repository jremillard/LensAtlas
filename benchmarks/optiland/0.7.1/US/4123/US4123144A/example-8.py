"""US4123144A/example-8: camera lens, 6 elements, 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 6
EPD = 100 / 2

ROWS = [  # radius, thickness, (index, Abbe number) at the e line
    (82.13, 7.67, (1.7343, 28.19)),  # 1
    (375.73, 0.38, None),
    (39.43, 13.8, (1.67133, 41.64)),
    (INF, 2.49, (1.7919, 25.55)),
    (28.74, 12.08, None),  # 5
    (INF, 12.84, None),  # 6: stop
    (-28.74, 1.92, (1.65222, 33.6)),
    (INF, 10.03, (1.79227, 47.15)),
    (-39.43, 0.38, None),
    (INF, 7.09, (1.79227, 47.15)),  # 10
    (-82.13, 71.77, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4123144A/example-8")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterialE(*glass) if glass else "air",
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
