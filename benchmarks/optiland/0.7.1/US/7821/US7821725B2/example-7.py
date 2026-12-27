"""US7821725B2/example-7: camera lens, 4 elements, 2.98 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 2.98 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.8972, 0.23, (1.509, 57)),  # 1
    (INF, 0.32, (1.47, 65)),  # 2: stop
    (INF, 0.17, (1.59, 30)),
    (1.7366, 0.9, None),
    (2.9346, 0.16, (1.57, 32)),  # 5
    (INF, 0.3, (1.47, 65)),
    (INF, 0.25, (1.571, 35)),
    (2.0535, 0.2, None),
    (INF, 0.5, (1.5163, 64)),
    (INF, 0.23, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.33501, -9.9711e-02, 1.1986e+00, -1.3543e+01, 7.4034e+01, -1.9965e+02, 2.08e+02, 0.0),
    4: (4.5625, 8.7911e-02, 8.1083e-01, 9.2733e-01, -3.5398e+01, 2.0752e+02, -3.5034e+02, 0.0),
    5: (-30.0, 1.3309e-02, -6.172e-01, 1.0949e+00, -9.587e-01, 4.2392e-01, -9.6215e-02, 1.4963e-02),
    8: (-3.5072, -6.9375e-02, -1.0731e-01, 7.9785e-02, -1.0276e-02, -1.0272e-02, 3.6958e-03, -3.2844e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7821725B2/example-7")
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
