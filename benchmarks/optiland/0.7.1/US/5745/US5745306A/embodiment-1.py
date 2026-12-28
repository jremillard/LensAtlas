"""US5745306A/embodiment-1: camera lens, 11 elements, 294 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 294 / 2.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 4.0, (1.5168, 64.1)),  # 1
    (INF, 0.6, None),
    (173.8655, 12.0, (1.49782, 82.52)),
    (-978.0647, 0.2, None),
    (133.6355, 15.0, (1.49782, 82.52)),  # 5
    (-464.694, 5.0, (1.804109, 46.54)),
    (332.9179, 46.3, None),
    (99.5535, 3.5, (1.744, 45)),
    (55.631, 15.9, (1.49782, 82.52)),
    (-1371.0602, 29.5505, None),  # 10
    (-169.9686, 2.7, (1.5168, 64.1)),
    (67.2847, 4.51, None),
    (-192.9273, 7.0, (1.80384, 33.89)),
    (-43.081, 2.8, (1.58913, 61.09)),
    (83.8867, 19.2807, None),  # 15
    (INF, 1.7, None),  # 16: stop
    (194.0386, 5.8, (1.518601, 69.98)),
    (-90.9579, 3.1, None),
    (-43.5951, 3.5, (1.79504, 28.56)),
    (-64.7897, 7.6, None),  # 20
    (-175.8037, 6.7, (1.48749, 70.41)),
    (-53.035, 14.5, None),
    (INF, 7.0, None),
    (INF, 2.0, (1.5168, 64.1)),
    (INF, 84.1335, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5745306A/embodiment-1")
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
