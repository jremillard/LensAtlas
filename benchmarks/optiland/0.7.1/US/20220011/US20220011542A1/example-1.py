"""US20220011542A1/example-1: camera lens, 15 elements, 17.9 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 17.9 / 1.44

ASPHERES = {  # surface: conic constant, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (2.851074, 0.0, 8.2101298e-05, -9.5739997e-06, 5.9588626e-07, -3.0455959e-08, -1.9480492e-09, 4.086445e-10, -1.4919699e-11, -1.825772e-13, -2.7147724e-14, 3.4618551e-15, -2.7227826e-18, -6.6705344e-18, 1.4994304e-19),
    2: (-5.329675, 0.0, 0.00031069943, -1.0193003e-05, -9.9029127e-07, 7.4165898e-09, 5.8171636e-09, 1.7037688e-10, -1.6321215e-11, -1.4903567e-12, -2.874621e-13, 5.1753338e-14, -2.5285882e-15, 4.0808858e-17, -8.7993111e-21),
    7: (-4.00259, 0.0, -5.978984e-05, 4.0272162e-07, -1.2393722e-06, 3.9428093e-07, -3.5102283e-08, -2.4364513e-09, 3.7344047e-10, 3.9820245e-11, -6.3260902e-12, -2.00734e-13, 7.3073525e-14, -4.4848603e-15, 9.4036412e-17),
    21: (-6.000003, 0.0, -1.5689881e-05, -6.5802732e-06, -6.92551e-07, 1.4479909e-08, 1.4122715e-08, -3.4964926e-10, -7.5590845e-11, 6.1173246e-12, -9.6603698e-13, 7.7251258e-14, 1.1107596e-15, -3.0214962e-16, 7.8465436e-18),
    22: (-2.421111, 0.0, 3.006597e-05, -1.9431301e-05, 3.3138973e-06, -4.3716353e-07, 2.8105186e-08, 1.7441042e-09, -1.5417488e-10, -2.3068826e-11, 1.2815061e-12, 2.3110962e-13, -2.7371328e-14, 1.2010839e-15, -2.1499728e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, (index, Abbe number)
    (42.5066, 2.26, (1.58313, 59.46)),  # 1
    (14.3565, 11.0287, None),
    (-100.1648, 1.02, (1.58313, 59.46)),
    (18.6299, 7.05, (1.8919, 37.13)),
    (-75.498, 0.97, (1.48749, 70.42)),  # 5
    (42.5062, 4.8671, None),
    (-20.6733, 3.28, (1.58313, 59.46)),
    (-13.9817, 1.66, (2.00069, 25.43)),
    (-31.4975, 0.3, None),
    (89.0372, 4.11, (1.95375, 32.32)),  # 10
    (-38.477, 3.139, None),
    (INF, 6.58, None),  # 12: stop
    (28.6629, 8.18, (1.59282, 68.62)),
    (-19.7999, 0.91, (1.85451, 25.15)),
    (INF, 0.4007, None),  # 15
    (INF, 5.85, (1.7725, 49.61)),
    (-15.454, 1.09, (1.85451, 25.15)),
    (-209.9846, 0.1389, None),
    (45.3596, 4.16, (2.00272, 19.32)),
    (-45.3596, 0.4, None),  # 20
    (16.1711, 1.3856, (1.8061, 40.73)),
    (11.0173, 6.72, None),
    (363.2443, 2.28, (1.603, 65.46)),
    (-62.1067, 0.92, (1.84667, 23.79)),
    (INF, 8.4141, None),  # 25
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 1.1, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US20220011542A1/example-1")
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
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
