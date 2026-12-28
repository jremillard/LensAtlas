"""US5757555A/table-6: camera lens, 7 elements, 392 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 392 / 4.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (179.9097, 4.0, (1.796681, 45.37)),  # 1
    (124.3145, 14.0, (1.49782, 82.52)),
    (-1110.6798, 91.9, None),
    (78.2074, 2.9, (1.79631, 40.9)),
    (57.4916, 13.0, (1.49782, 82.52)),  # 5
    (132.1039, 66.53923, None),
    (-131.3538, 5.0, (1.69911, 27.83)),
    (-59.0345, 3.0, (1.531721, 48.97)),
    (82.1713, 24.72125, None),
    (INF, 2.0, None),  # 10: stop
    (201.605, 5.0, (1.49782, 82.52)),
    (-133.4782, 160.7871, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5757555A/table-6")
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
