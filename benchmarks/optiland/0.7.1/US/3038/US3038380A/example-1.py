"""US3038380A/example-1: camera lens, 7 elements, 1 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.70887, 0.18589, (1.62041, 60.3)),  # 1
    (-1.83258, 0.03724, (1.50137, 56.5)),
    (0.28631, 0.11142, None),
    (0.95897, 0.23023, (1.7552, 27.5)),
    (2.37442, 0.04494, None),  # 5
    (INF, 0.10571, None),  # 6: stop
    (-0.53539, 0.07447, (1.6516, 58.4)),
    (-0.21315, 0.02274, (1.72339, 38)),
    (0.95212, 0.12393, (1.66672, 48.4)),
    (-0.42835, 0.00284, None),  # 10
    (-3.01095, 0.06196, (1.69067, 54.9)),
    (-0.6838, 1.1613, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3038380A/example-1")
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
