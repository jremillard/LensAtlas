"""US5757555A/embodiment-1: camera lens, 10 elements, 294 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 294 / 4.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (102.6704, 4.0, (1.79631, 40.9)),  # 1
    (77.3892, 11.0, (1.49782, 82.52)),
    (865.8373, 65.6, None),
    (54.8552, 2.9, (1.79631, 40.9)),
    (37.743, 12.7, (1.49782, 82.52)),  # 5
    (759.906, 29.37081, None),
    (-126.4606, 2.0, (1.796681, 45.37)),
    (85.4096, 2.0, None),
    (6541.5971, 6.0, (1.80384, 33.89)),
    (-31.9679, 2.0, (1.64, 60.03)),  # 10
    (63.7048, 12.24393, None),
    (INF, 1.5, None),  # 12: stop
    (333.3759, 4.5, (1.48749, 70.41)),
    (-103.058, 3.0, None),
    (-33.1342, 3.0, (1.79504, 28.56)),  # 15
    (-45.906, 2.9, None),
    (-171.2558, 5.0, (1.48749, 70.41)),
    (-42.4103, 113.37196, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5757555A/embodiment-1")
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
