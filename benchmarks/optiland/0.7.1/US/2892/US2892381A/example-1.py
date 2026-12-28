"""US2892381A/example-1: camera lens, 6 elements, 1219.2 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1219.2 / 4.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (441.579, 42.6466, (1.61272, 58.6)),  # 1
    (1027.227, 3.7592, None),
    (298.1198, 31.2928, (1.60565, 37.9)),
    (147.2946, 81.3816, (1.62041, 60.3)),
    (214.7316, 6.774, None),  # 5
    (INF, 268.689, None),  # 6: stop
    (-236.2454, 75.1332, (1.62041, 60.3)),
    (-161.163, 34.8234, (1.60565, 37.9)),
    (-351.2058, 3.7592, None),
    (10433.81, 43.815, (1.60565, 37.9)),  # 10
    (-764.413, 772.033, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2892381A/example-1")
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
