"""US2799207A/embodiment-3: camera lens, 5 elements, 1 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1 / 3.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.346433, 0.10479, (1.62041, 60.3)),  # 1
    (0.857784, 0.00283, None),
    (0.300014, 0.05098, (1.76182, 26.5)),
    (0.215461, 0.1122, None),
    (INF, 0.12004, None),  # 5: stop
    (-0.218585, 0.01643, (1.71736, 29.5)),
    (1.94815, 0.09063, (1.69067, 55.2)),
    (-0.31324, 0.00283, None),
    (-3.00014, 0.06231, (1.7552, 27.5)),
    (-0.525852, 0.7342, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2799207A/embodiment-3")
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
