"""US8223439B2/example-1: camera lens, 11 elements, 15.5 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 15.5 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (64.5, 2.7, (1.804, 46.6)),  # 1: stop
    (18.5, 10.03, None),
    (38.354, 2.3, (1.48749, 70.2)),
    (12.731, 6.06, None),
    (-270.974, 1.2, (1.497, 81.5)),  # 5
    (24.738, 4.68, (1.8061, 33.3)),
    (-39.277, 0.5, None),
    (-42.382, 2.72, (1.53667, 48.8)),
    (-14.485, 3.03, (1.8351, 42)),
    (72.84, 6.97, None),  # 10
    (-58.118, 0.33, None),
    (30.793, 7.1, (1.6357, 35.6)),
    (-41.641, 3.34, None),
    (-250.083, 1.2, (1.834, 37.2)),
    (26.924, 4.37, (1.497, 81.5)),  # 15
    (-23.334, 0.12, None),
    (38.196, 5.75, (1.497, 81.5)),
    (-15.351, 2.1, (1.8061, 33.3)),
    (-39.005, 42.107838, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8223439B2/example-1")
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
