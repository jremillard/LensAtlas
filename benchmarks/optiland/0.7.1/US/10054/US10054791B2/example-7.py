"""US10054791B2/example-7: wide-angle lens, 6 elements, 3.305 mm, f/2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.305 / 2.28

ROWS = [  # radius, thickness, (index, Abbe number)
    (46.3758, 1.01, (1.58313, 59.38)),  # 1
    (3.3668, 2.494, None),
    (-14.4473, 2.185, (1.8061, 40.93)),
    (-9.4876, 1.59, None),
    (INF, 0.25, None),  # 5: stop
    (8.9451, 0.8, (1.92286, 18.9)),
    (6.8588, 1.945, None),
    (9.4375, 2.351, (1.61881, 63.85)),
    (-7.124, 0.155, None),
    (7.2603, 3.527, (1.61881, 63.85)),  # 10
    (-5.7164, 0.58, None),
    (-4.3444, 1.03, (1.92286, 18.9)),
    (-29.176, 2.9218, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0327202, -5.923333e-05, 1.6622778e-06, 1.0397916e-07, 2.7050247e-10, -3.6932844e-11, -2.2402612e-12),
    2: (-0.01980039, -2.8689402e-04, 2.1692241e-05, -2.6848899e-06, -1.0428372e-06, -2.4352323e-08, 1.2497274e-08),
    3: (3.9694277, -2.2924366e-05, -1.472449e-04, 3.3461636e-05, -2.5150332e-06, -4.6174102e-08, 1.9894415e-08),
    4: (-3.9099924, -1.362111e-04, 3.5068758e-05, 7.3135983e-06, -2.1791514e-06, 1.9558743e-07, 2.1777333e-08),
    8: (-3.3612553, 3.4471265e-04, -9.7181061e-05, -2.5002782e-06, -1.5481362e-06, 8.3508545e-09, -1.4760971e-08),
    9: (-1.066531916, -1.0428498e-04, -5.3405254e-05, 1.130641e-07, -8.0820586e-07, 1.6002736e-09, -9.9924589e-10),
    10: (-0.5894657, -4.2462103e-05, -4.4621273e-06, 7.909111e-07, 2.0366571e-08, 2.4018607e-08, -5.6182023e-09),
    11: (-0.03122356, 1.7926632e-05, 1.3281746e-05, 6.4964412e-07, -4.0400932e-08, 5.8714236e-09, -5.5298781e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10054791B2/example-7")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
