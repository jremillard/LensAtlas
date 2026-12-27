"""US11719913B2/example-1: seven-element miniature lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876

L = (1.546, 56.11)
H = (1.666, 20.4)

ROWS = [  # radius, thickness, glass, k, A4 to A20
    (2.2411, 0.5064, L, 0.0112, 1.188e-04, -3.2058e-03, 1.0434e-02, -1.7481e-02, 1.6931e-02, -9.985e-03, 3.5156e-03, -6.8136e-04, 5.5529e-05),
    (3, 0.01, None),
    (3, 0.6, L),
    (12.4218, 0.1406, None, 8.2007, -7.5869e-02, 1.0831e-01, -8.0657e-02, 1.1581e-02, 3.7771e-02, -3.9513e-02, 1.8778e-02, -4.5498e-03, 4.5437e-04),
    (INF, -0.0883, None),
    (6.8039, 0.3846, H, -1.462, -8.8668e-02, 1.2203e-01, -8.6584e-02, 7.2487e-03, 5.5008e-02, -5.9972e-02, 3.1302e-02, -8.4687e-03, 9.5533e-04),
    (3.5718, 0.4073, None, -0.6934, -2.6692e-02, 1.8996e-02, 4.6871e-02, -1.418e-01, 2.0022e-01, -1.7504e-01, 9.8032e-02, -3.2744e-02, 5.0128e-03),
    (24.3871, 0.5277, L, 1.7261, -3.7405e-02, 1.0099e-02, 1.616e-03, -1.0979e-01, 2.7881e-01, -3.5955e-01, 2.5908e-01, -9.9668e-02, 1.6028e-02),
    (35.1612, 0.2765, None, 2.0653, -4.7487e-02, 4.3494e-03, 2.3907e-02, -7.2394e-02, 8.636e-02, -6.2407e-02, 2.827e-02, -7.4033e-03, 8.697e-04),
    (24.0415, 0.4276, H, 98.3956, -8.3706e-02, 5.4778e-03, 3.2938e-02, -5.6108e-02, 4.8074e-02, -2.8177e-02, 1.1398e-02, -2.6923e-03, 2.6761e-04),
    (13.0562, 0.3704, None, -28.1672, -7.353e-02, 9.725e-03, -3.1779e-04, 8.4417e-03, -1.2687e-02, 7.8228e-03, -2.3898e-03, 3.5988e-04, -2.1409e-05),
    (-480.1562, 0.9668, L, -99, -1.7252e-02, -4.0167e-03, -1.2859e-02, 1.9155e-02, -1.1993e-02, 4.2183e-03, -8.7369e-04, 9.9717e-05, -4.8205e-06),
    (-1.6925, 0.3194, None, -8.6073, -8.621e-02, 8.1244e-02, -6.4602e-02, 3.4073e-02, -1.0969e-02, 2.1619e-03, -2.5631e-04, 1.6836e-05, -4.7166e-07),
    (-5.7813, 0.481, (1.536, 55.74), -1.8131, -5.9232e-02, 8.5919e-03, 2.1359e-03, -7.1448e-04, 8.037e-05, -3.6031e-06, -3.4961e-08, 8.8293e-09, -2.2678e-10),
    (1.9566, 0.2986, None, -9.5292, -4.9059e-02, 1.5789e-02, -3.872e-03, 6.4611e-04, -7.2126e-05, 5.1375e-06, -2.1558e-07, 4.6461e-09, -3.6703e-11),
    (INF, 0.4276, (1.517, 64.2)),
    (INF, 0.8338, None),
]  # fmt: skip

FIRST = (1, 3, 6, 8, 10, 12, 14)  # first surface of each element


def value(x):
    return float(np.ravel(x)[0])


def build(rows, stop, epd):
    lens = Optic("US11719913B2/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        extra = {}
        if shape:
            conic, *terms = shape
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {"f": value(build(ROWS, 5, 5.7 / 4).paraxial.f2())}
for number, first in enumerate(FIRST, start=1):
    element = build(ROWS[first - 1 : first + 1], 1, 0.1)
    out[f"f_element{number}"] = value(element.paraxial.f2())
print(json.dumps(out))
