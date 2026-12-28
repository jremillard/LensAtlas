"""US2601805A/example-1: camera lens, 6 elements, 100 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 100 / 1.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (85.5, 11.6, (1.7456, 44.6)),  # 1
    (408.3, 1.5, None),
    (40.35, 17.0, (1.62, 60)),
    (156.05, 3.5, (1.621, 36.2)),
    (25.05, 11.0, None),  # 5
    (INF, 11.0, None),  # 6: stop
    (-36.8, 3.5, (1.689, 30.9)),
    (55, 23.0, (1.7456, 44.6)),
    (-51.5, 1.0, None),
    (123.5, 17.0, (1.7456, 44.6)),  # 10
    (-204.95, 54.71, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2601805A/example-1")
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
