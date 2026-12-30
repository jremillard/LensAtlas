"""Wide-angle projection lens with room for a mirror, 88.7 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    1: (-1.074, 0.096886, -0.0041778, 0.0025627, -0.001586, -0.0001734, 8.6412e-05, 6.5876e-06, 4.5323e-06, -1.6107e-06, 2.4838e-07, -1.513e-07, 2.5948e-08),
    2: (-0.4224, 0.085412, -0.0013977, -0.0013961, 0.0051023, -0.00022879, -0.00084912, -0.00018917, 6.5371e-06, 5.713e-05, 2.1605e-06, 1.5269e-06, -1.6619e-06),
    10: (0.0, 0.0053583, -0.00050042, -0.063243, 0.20726, -0.32285, 0.17207, 0.037605, 0.0025813, -0.10744, 0.057292, 0.0, 0.0),
    11: (0.0, 0.002062, -0.020907, 0.17092, -0.42399, 0.39867, -0.044104, -0.067401, -0.1878, 0.23043, -0.064771, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-2.1549, 0.847, 1.491),  # 1
    (-4.4133, 1.0947, None),
    (-26.1233, 0.2149, 1.6779),
    (2.4386, 6.2302, None),
    (11.0429, 0.7016, 1.804),  # 5
    (-11.608, 3.1052, None),
    (INF, 1.3065, None),
    (INF, 0.6211, None),
    (INF, 0.6584, None),
    (1.9109, 0.2484, 1.491),  # 10
    (1.854, 0.3765, None),
    (5.5221, 0.1074, 1.8061),
    (1.7494, 0.7829, 1.48749),
    (-28.504, 0.3422, None),
    (4.0854, 1.2081, 1.497),  # 15
    (-2.8259, 0.9564, None),
    (INF, 2.9686, 1.51633),
    (INF, 0.0, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7289270B2/embodiment-7")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["image"] = focus(lens)
print(json.dumps(out))
