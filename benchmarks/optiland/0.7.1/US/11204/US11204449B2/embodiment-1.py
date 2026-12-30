"""Miniature camera lens, 6 elements, f/1.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.011312, 0.00042375, 0.001463, -0.0020733, 0.001889, -0.00091014, 0.00020045, -1.5683e-05, 0.0, 0.0),
    2: (0.0, 0.0013123, 0.0078365, -0.0063708, 0.0027066, -0.00078398, 0.00019581, -2.7302e-05, 0.0, 0.0),
    3: (30.576, -0.020462, 0.031549, -0.028741, 0.019628, -0.0092053, 0.0027185, -0.00036405, 0.0, 0.0),
    4: (0.71003, -0.019588, 0.030137, -0.020729, 0.012497, -0.0041803, 0.00076776, 5.352e-05, 0.0, 0.0),
    5: (0.0, -0.046786, 0.024368, -0.053859, 0.068969, -0.062032, 0.034845, -0.011196, 0.0015903, 0.0),
    6: (-51.351, -0.048783, 0.02169, -0.01824, 0.0051167, 7.4972e-05, -0.00066636, 0.00016444, 0.0, 0.0),
    7: (-10.648, -0.065256, 0.012772, -0.0010721, 0.0022219, -0.0021872, 0.00070264, -8.1894e-05, 0.0, 0.0),
    8: (18.82, -0.055661, -0.002451, 0.0081552, -0.003046, 0.00092616, -0.00021174, 2.0094e-05, 0.0, 0.0),
    9: (0.0, 0.012384, -0.015699, 0.0079616, -0.0042191, 0.001502, -0.00032375, 4.1204e-05, -2.8391e-06, 8.1308e-08),
    10: (-6.5543, 0.015787, -0.012561, 0.008313, -0.0040858, 0.0011962, -0.00020571, 2.0608e-05, -1.1187e-06, 2.5527e-08),
    11: (-0.17242, -0.053902, 0.017472, -0.0035823, 0.00065292, -9.1114e-05, 8.4183e-06, -4.774e-07, 1.5065e-08, -2.0285e-10),
    12: (-8.9629, -0.046046, 0.015169, -0.0037013, 0.00061717, -6.9285e-05, 5.0274e-06, -2.2087e-07, 5.1867e-09, -4.7166e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.216, 0.841, 1.5439),  # 1
    (57.633, 0.139, None),
    (9.696, 0.3, 1.6713),
    (3.179, 0.502, None),
    (12.424, 0.421, 1.5835),  # 5
    (8.723, 0.28, None),
    (6.2, 0.301, 1.615),
    (10.709, 0.709, None),
    (38.564, 0.817, 1.5439),
    (-2.303, 0.639, None),  # 10
    (-6.529, 0.35, 1.5352),
    (2.101, 0.3, None),
    (INF, 0.21, 1.5168),
    (INF, 0.691, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11204449B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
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
out["bf"] = focus(lens)
out["f"] = focal_length(lens)
print(json.dumps(out))
