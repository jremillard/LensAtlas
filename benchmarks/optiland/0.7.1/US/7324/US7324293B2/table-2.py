"""US7324293B2/table-2: camera lens, 8 elements, 20.6 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 20.6 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (27.251, 2.76, (1.5864, 48.4)),  # 1: stop
    (97.504, 0.1, None),
    (15.993, 1.2, (1.77, 49)),
    (7.599, 3.54, None),
    (37.038, 1.2, (1.804, 46.6)),  # 5
    (9.052, 3.04, None),
    (15.781, 4.25, (1.75692, 26.8)),
    (-64.512, 3.58, None),
    (172.756, 2.51, (1.54001, 46.4)),
    (-11.089, 1.0, (1.807, 28)),  # 10
    (34.342, 0.87, None),
    (-105.548, 2.82, (1.48749, 70.2)),
    (-10.386, 0.1, None),
    (-167.462, 2.21, (1.65, 57.2)),
    (-18.013, 37.80677, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7324293B2/table-2")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
