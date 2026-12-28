"""US2807983A/example-2: camera lens, 6 elements, 100 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (59.606, 9.087, (1.717, 47.9)),  # 1
    (161.485, 0.104, None),
    (34.105, 9.021, (1.691, 54.8)),
    (102.703, 3.786, None),
    (126.178, 4.297, (1.7274, 28.4)),  # 5
    (21.393, 13.47, None),
    (INF, 10.005, None),  # 7: stop
    (-22.424, 2.272, (1.6034, 38)),
    (-28.35, 0.104, None),
    (-1612.96, 11.737, (1.713, 53.9)),  # 10
    (-36.188, 5.339, None),
    (-44.612, 1.761, (1.6034, 42.5)),
    (-60.297, 50.725, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2807983A/example-2")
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
