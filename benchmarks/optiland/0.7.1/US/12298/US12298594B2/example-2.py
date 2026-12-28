"""US12298594B2/example-2: microscope objective, 13 elements, 3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1934  # um
STOP = 1  # not given in the patent
EPD = 0.374999

ROWS = [  # radius, thickness, index
    (INF, 21.88863, None),  # 1
    (INF, -21.88863, None),
    (-37.79722, 2.7, 1.50135),
    (19.36264, 29.23541, None),
    (269.98836, 4.05, 1.50135),  # 5
    (-20.24852, 0.405, None),
    (38.18273, 2.7, 1.56026),
    (12.48357, 54.81131, None),
    (-19.36264, 4.05, 1.56026),
    (108.03897, 3.4062, None),  # 10
    (-129.72959, 8.1, 1.50135),
    (-36.45875, 0.405, None),
    (269.98836, 9.45, 1.50135),
    (-51.99409, 0.405, None),
    (269.98836, 4.725, 1.56026),  # 15
    (60.88181, 1.07561, None),
    (56.96619, 14.58, 1.50135),
    (-93.31116, 0.405, None),
    (78.18587, 4.05, 1.56026),
    (36.91061, 3.37633, None),  # 20
    (46.17257, 12.15, 1.50135),
    (-269.98836, 2.69887, None),
    (35.13934, 9.45, 1.50135),
    (91.81046, 0.405, None),
    (23.9463, 9.18, 1.56026),  # 25
    (38.4389, 0.405, None),
    (15.46305, 9.045, 1.56026),
    (27.5553, 7.70294, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12298594B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """From the last surface before the image plane."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
