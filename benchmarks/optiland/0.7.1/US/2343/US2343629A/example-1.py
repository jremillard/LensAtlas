"""US2343629A/example-1: camera lens, 4 elements, 100 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 3.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (36, 5.8, (1.611, 57.2)),  # 1
    (INF, 0.7, None),
    (57.2, 4.3, (1.617, 36.6)),
    (51.8, 3.7, None),
    (-62.5, 3.6, (1.617, 36.6)),  # 5
    (36, 4.891, None),
    (INF, 4.009, None),  # 7: stop
    (130.3, 5.3, (1.611, 57.2)),
    (-47.6, 81.2, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2343629A/example-1")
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
