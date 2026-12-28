"""US8427762B2/example-6: camera lens, 8 elements, 51.7 mm, f/1.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 51.7 / 1.41

ROWS = [  # radius, thickness, (index, Abbe number)
    (79.128, 2.61, (1.8, 29.8)),  # 1
    (140.443, 0.15, None),
    (50.901, 5.25, (1.59282, 68.6)),
    (672.458, 0.15, None),
    (27.169, 5.11, (1.59282, 68.6)),  # 5
    (39.794, 2.05, None),
    (107.583, 1.8, (1.58144, 40.8)),
    (19.565, 6.99, None),
    (INF, 8.7, None),  # 9: stop
    (-19.019, 3.48, (1.84666, 23.8)),  # 10
    (-160.342, 5.98, (1.7725, 49.6)),
    (-29.577, 0.15, None),
    (-198.696, 4.98, (1.883, 40.8)),
    (-37.98, 0.15, None),
    (101.178, 3.38, (1.7725, 49.6)),  # 15
    (-439.751, 39.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8427762B2/example-6")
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
