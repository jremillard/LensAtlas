"""US9323029B2/example-5: miniature camera lens, 6 elements, 4.8 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.8 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.16227, None),  # 1: stop
    (2.56617, 0.74504, (1.54488, 54.867)),
    (-279.59191, 0.02999, None),
    (5.55873, 0.26261, (1.6335, 23.618)),
    (3.52032, 0.56833, None),  # 5
    (16.10776, 0.44746, (1.54488, 54.867)),
    (21.43481, 0.30496, None),
    (34.97635, 0.55998, (1.54488, 54.867)),
    (-2.16409, 0.09676, None),
    (-1.41595, 0.48991, (1.6335, 23.618)),  # 10
    (-1.73061, 0.46965, None),
    (-1631.98652, 1.01415, (1.54488, 54.867)),
    (1.75954, 0.5193, None),
    (INF, 0.27263, (1.51633, 64.141)),
    (INF, 0.30613, None),  # 15
]

ASPHERES = {  # surface: K, A4, A5, ... A14
    2: (0.2754224, -1.2294572e-02, -9.4539101e-03, 5.1644397e-02, -1.1683125e-01, -2.5150959e-02, 9.2362298e-01, -2.6152992e+00, 3.5867536e+00, -2.6761328e+00, 1.0405994e+00, -1.6551494e-01),
    3: (7.679478, -1.9570083e-01, 1.024181e-01, -7.7630965e-01, 5.0147585e+00, -1.0624451e+01, 9.7710502e+00, -1.4607089e+00, -5.343394e+00, 5.2397157e+00, -2.1066471e+00, 3.3019722e-01),
    4: (-13.235111, -2.5479186e-01, 7.0783446e-02, 4.8845556e-01, -1.4039106e-01, -5.0505518e-01, 2.5537162e-01, 9.9394917e-02, -1.8158621e-01, 3.656425e-01, -3.4046607e-01, 1.0127367e-01),
    5: (-7.8514946, -7.846091e-02, 4.1556935e-02, 1.0242472e-01, -4.4967603e-02, -1.5808509e-02, -5.9336918e-02, 3.1597619e-02, 6.5597491e-02, -6.4620925e-02, 1.772895e-02, -8.9350683e-04),
    6: (-9.4261045, -1.1010505e-01, 1.1642019e-01, 1.1459255e-01, -1.1473752e+00, 2.4731896e+00, -1.8228165e+00, -1.4398511e+00, 3.9237412e+00, -3.1876349e+00, 1.1938789e+00, -1.7425119e-01),
    7: (-4234.3104, -1.4520054e-01, 2.1913424e-01, -2.1188298e-02, -1.0819092e+00, 2.398872e+00, -2.6142888e+00, 1.8798847e+00, -1.2241707e+00, 7.5873709e-01, -3.0910516e-01, 5.2776778e-02),
    8: (99.00001, -1.4302348e-01, 1.1167432e-01, 9.144973e-02, -5.708622e-01, 6.4976736e-01, 4.3731319e-01, -2.0138655e+00, 2.4333609e+00, -1.4978792e+00, 4.766064e-01, -6.2457827e-02),
    9: (0.4194715, -1.7620857e-01, 3.6531965e-01, 6.2148123e-01, -2.7286084e+00, 4.1627223e+00, -3.5480144e+00, 9.9725736e-01, 1.2765217e+00, -1.466161e+00, 5.9025391e-01, -8.6410299e-02),
    10: (-4.015761, -1.1586213e-01, 4.2856289e-01, -7.1008505e-02, -6.1281159e-01, 4.9642618e-01, -2.1072184e-01, 1.6604027e-01, 4.01587e-03, -1.3663197e-01, 8.1663948e-02, -1.4548198e-02),
    11: (-0.86920812, 1.2485571e-01, 6.342572e-02, -9.662511e-02, -4.1734724e-02, 3.9379599e-02, 1.1087594e-02, -6.3489211e-03, -4.1325414e-03, 2.4384492e-03, -3.3945016e-04, 6.6486053e-06),
    12: (-11.138657, -6.9500888e-02, 1.6529908e-02, 3.6719459e-03, -6.7226849e-03, 3.0701421e-03, 1.2713804e-04, 2.5342672e-04, -3.5168597e-04, 7.8564959e-05, 3.7983635e-07, -9.353431e-07),
    13: (-5.6258698, -5.9489704e-02, 3.8750727e-02, -1.0980977e-02, 1.0589253e-03, 1.9581248e-04, -7.5622362e-05, 1.442008e-05, -7.2336515e-06, 2.4666383e-06, -3.4021114e-07, 1.114317e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9323029B2/example-5")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
