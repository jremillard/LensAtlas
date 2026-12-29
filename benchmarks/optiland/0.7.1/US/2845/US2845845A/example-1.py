"""US2845845A/example-1: camera lens, 8 elements, 100 mm, f/5.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 5.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (41.22, 4.04, (1.657, 57)),  # 1
    (27.44, 37.02, None),
    (58.11, 2.69, (1.717, 48)),
    (18.03, 12.91, (1.691, 54)),
    (-26.37, 3.23, (1.62427, 46.8)),  # 5
    (145.29, 0.96, None),
    (INF, 0.94, None),  # 7: stop
    (-140.37, 3.12, (1.62411, 57)),
    (25.47, 12.48, (1.691, 54)),
    (-17.42, 2.6, (1.717, 48)),  # 10
    (-56.15, 35.77, None),
    (-26.51, 4.42, (1.6531, 33.5)),
    (-39.82, 58.76, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2845845A/example-1")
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
