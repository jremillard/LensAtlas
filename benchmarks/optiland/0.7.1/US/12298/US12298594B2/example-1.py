"""US12298594B2/example-1: microscope objective, 13 elements, 3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1934  # um
STOP = 1  # not given in the patent
EPD = 0.375001

ROWS = [  # radius, thickness, index
    (INF, 17.61258, None),  # 1
    (INF, -17.61258, None),
    (-30.23596, 2.5509, 1.50135),
    (15.56829, 21.66693, None),
    (361.14864, 3.18863, 1.50135),  # 5
    (-17.92609, 0.38264, None),
    (34.12808, 2.5509, 1.56026),
    (12.12313, 24.06446, None),
    (-14.29305, 3.82635, 1.56026),
    (-22.28283, 21.42547, None),  # 10
    (-27.18939, 3.82635, 1.56026),
    (170.60669, 2.8337, None),
    (-162.792, 8.29043, 1.50135),
    (-34.12808, 0.38264, None),
    (440.08937, 7.6527, 1.50135),  # 15
    (-74.57223, 0.38264, None),
    (80.06956, 8.92815, 1.50135),
    (-173.59835, 0.38264, None),
    (103.56958, 3.82635, 1.56026),
    (40.51639, 2.82213, None),  # 20
    (52.7521, 9.54037, 1.50135),
    (-399.12147, 0.38264, None),
    (39.38525, 8.95366, 1.50135),
    (147.66752, 0.38264, None),
    (23.82242, 8.55827, 1.50135),  # 25
    (39.53815, 0.38264, None),
    (15.89263, 8.7751, 1.56026),
    (28.1837, 9.87534, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12298594B2/example-1")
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
