"""US5640277A/embodiment-1: camera lens, 9 elements, 85 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 85 / 1.43

ROWS = [  # radius, thickness, (index, Abbe number)
    (54.6447, 10.4, (1.603, 65.42)),  # 1
    (386.2789, 0.1, None),
    (41.3841, 8.1, (1.80411, 46.55)),
    (69.6421, 4.7, None),
    (108.1534, 2.4, (1.71736, 29.46)),  # 5
    (28.1317, 17.7999, None),
    (46.3814, 4.4, (1.80454, 39.61)),
    (238.4203, 2.4, None),
    (-84.9337, 2.2, (1.64831, 33.75)),
    (44.2102, 4.0, None),  # 10
    (INF, 3.4, None),  # 11: stop
    (-53.7011, 2.0, (1.6727, 32.17)),
    (65.2634, 9.5, (1.86994, 39.82)),
    (-57.8447, 0.1, None),
    (93.4589, 3.5, (1.78797, 47.47)),  # 15
    (-213.8583, 1.2001, None),
    (-326.6053, 2.0, (1.7481, 52.3)),
    (-245.1387, 38.12, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5640277A/embodiment-1")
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
