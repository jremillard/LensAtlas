"""US12498542B2/example-9: wide-angle lens, 11 elements, 10.8 mm, f/2.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 10.8 / 2.79

ROWS = [  # radius, thickness, (index, Abbe number)
    (49.7169, 2.6649, (1.497, 81.54)),  # 1
    (13.5614, 2.1148, None),
    (51.4567, 1.0268, (1.6968, 55.46)),
    (11.992, 2.3852, None),
    (9.8297, 2.2182, (2.001, 29.14)),  # 5
    (9.8727, 3.7226, None),
    (-64.9376, 1.3475, (1.4971, 81.56)),
    (20.4854, 0.5437, None),
    (17.6329, 5.2299, (1.963, 24.11)),
    (10.4041, 2.5586, (1.60311, 60.64)),  # 10
    (-12.6649, 0.476, None),
    (INF, 0.6, None),  # 12: stop
    (11.9069, 3.6049, (1.95375, 32.32)),
    (8.0053, 1.3503, (1.788, 47.37)),
    (15.7402, 0.6091, None),  # 15
    (-54.2183, 2.0058, (1.8061, 40.73)),
    (-10.1755, 2.3627, None),
    (-9.5471, 2.2646, (1.74, 28.3)),
    (-663.1708, 4.0426, (1.755, 52.32)),
    (-13.7554, 10.0113, None),  # 20
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    3: (-4.842325, 6.9346998e-04, 4.4198015e-04, 4.8641218e-04, -1.6472213e-04, 1.7397975e-05, -4.0996031e-07, -1.5027513e-08, -4.491605e-09, 4.2056427e-10, -2.4578703e-11, 9.6359281e-12, -1.3264038e-12, 7.2734461e-14, -1.4767572e-15),
    4: (0.3993535, 9.9508542e-04, 1.288887e-03, -4.623435e-04, 3.9372888e-04, -1.426074e-04, 2.3245139e-05, -1.5632738e-06, -2.6204838e-08, 1.3820548e-08, -2.3295038e-09, 3.4439142e-10, -3.0191368e-11, 1.2947056e-12, -2.1050417e-14),
    7: (1.4889624, 2.4962587e-04, -1.3972247e-04, -8.8410269e-05, 3.1219691e-05, -1.3723563e-06, -5.9116929e-07, -2.4106233e-08, 2.1453837e-08, -2.3821349e-09, 2.2975152e-09, -8.7039307e-10, 1.2789196e-10, -7.6790475e-12, 1.1970268e-13),
    8: (-3.3312973, -1.8642656e-05, 2.1244279e-04, -3.4063716e-04, 1.634964e-04, -2.76563e-05, -3.0550082e-06, 1.5807954e-06, -4.5504562e-08, -4.0264316e-08, 5.6728536e-09, -3.5102927e-10, 1.0406425e-11, 3.5954705e-12, -4.1138208e-13),
    16: (5.1929924, -1.5778292e-04, 5.6403685e-04, -2.8219761e-04, 1.0429342e-04, -1.6480384e-05, -5.1868999e-07, 6.1191051e-07, 1.2312066e-08, -9.507346e-09, -5.5377446e-09, 1.4927624e-09, -1.2373516e-10, 2.0361216e-11, -2.8226907e-12),
    17: (0.1360746, 3.1624296e-04, 1.2335393e-05, 2.0807406e-04, -1.1334257e-04, 3.9184222e-05, -5.9038338e-06, 1.1252181e-08, 1.0505227e-07, -1.3425138e-09, -6.998343e-10, -3.514709e-10, 8.180875e-11, -1.7168203e-12, -2.828971e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12498542B2/example-9")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
