"""US3736049A/example-1: camera lens, 9 elements, 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 100 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (227.238, 11.189, (1.62299, 58.1)),  # 1
    (76.224, 22.727, None),
    (237.762, 16.434, (1.744, 44.9)),
    (5956.748, 0.35, None),
    (213.252, 6.993, (1.62299, 58.1)),  # 5
    (63.986, 38.461, None),
    (117.098, 23.427, (1.7725, 49.5)),
    (-134.266, 15.743, (1.5168, 64.2)),
    (321.241, 5.245, None),
    (297.203, 17.483, (1.5168, 64.2)),  # 10
    (-106.388, 1.597, None),
    (INF, 18.683, None),  # 12: stop
    (-67.133, 18.881, (1.7847, 26.1)),
    (253.497, 4.895, None),
    (-244.755, 11.888, (1.74443, 47.9)),  # 15
    (-76.923, 0.35, None),
    (875.524, 12.238, (1.713, 53.9)),
    (-127.295, 136.1, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3736049A/example-1")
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
