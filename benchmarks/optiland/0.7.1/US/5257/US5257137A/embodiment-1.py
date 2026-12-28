"""US5257137A/embodiment-1: camera lens, 9 elements, 51.6 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 51.6 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 10.0, (1.5168, 64.1)),  # 1
    (INF, 43.0605, None),
    (35.336, 3.5, (1.76684, 46.8)),
    (17.014, 9.0, None),
    (31.805, 3.5, (1.80518, 25.4)),  # 5
    (71.705, 0.1, None),
    (36.369, 5.0, (1.79668, 45.4)),
    (-72.941, 2.0, (1.71736, 29.5)),
    (32.415, 6.14, None),
    (INF, 2.7, None),  # 10: stop
    (-55.01, 2.5, (1.86074, 23)),
    (71.364, 0.7, None),
    (222.194, 7.3, (1.79668, 45.4)),
    (-24.641, 0.1, None),
    (35.473, 3.5, (1.79631, 40.9)),  # 15
    (55.18, 4.4407, None),
    (259.906, 6.0, (1.60717, 40.3)),
    (-33.23, 1.7, None),
    (-31.796, 2.0, (1.79668, 45.4)),
    (664.6, 45.047, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5257137A/embodiment-1")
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
