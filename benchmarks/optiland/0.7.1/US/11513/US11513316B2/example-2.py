"""US11513316B2/example-2: camera lens, 10 elements, 18.014 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 18.014 / 2.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.3246, 1.5612, (2.001, 29.1)),  # 1
    (18.8053, 0.2, None),
    (11.3735, 0.6, (1.51823, 59)),
    (6.2902, 3.6617, None),
    (INF, 2.1921, None),  # 5: stop
    (-30.5033, 1.9102, (1.7725, 49.5)),
    (-5.3636, 0.01, (1.56732, 42.8)),
    (-5.3636, 0.6, (1.75211, 25)),
    (-14.7867, 1.0293, None),
    (-7.2121, 0.75, (1.69895, 30)),  # 10
    (142.5787, 0.01, (1.56732, 42.8)),
    (142.5787, 2.793, (2.001, 29.1)),
    (-12.5591, 2.2115, None),
    (-56.1954, 3.3711, (1.7725, 49.5)),
    (-12.6565, 1.3, None),  # 15
    (-58.9719, 0.7, (1.80809, 22.8)),
    (INF, 15.102802, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (0.0, 5.34374e-05, -9.46644e-06, 3.37504e-06, -5.37095e-07, 4.39385e-08, -1.44592e-09),
    14: (0.0, 1.96784e-06, -3.08457e-07, 1.45813e-08, -1.91592e-10, 0.0, 0.0),
    15: (-0.998321, 2.46609e-05, -5.39172e-07, 2.0028e-08, -2.81286e-10, 2.19599e-12, -1.52395e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11513316B2/example-2")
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
