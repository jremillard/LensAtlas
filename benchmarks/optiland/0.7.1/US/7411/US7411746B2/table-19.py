"""US7411746B2/table-19: camera lens, 9 elements, 21.6 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 21.6 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (31.888, 2.86, (1.75593, 50.7)),  # 1: stop
    (105.492, 0.25, None),
    (20.861, 1.1, (1.83481, 42.7)),
    (8.408, 6.37, None),
    (47.737, 1.0, (1.72679, 53.7)),  # 5
    (8.603, 3.47, (1.74004, 30.2)),
    (-103.73, 3.34, None),
    (-16.632, 5.0, (1.77937, 26.6)),
    (-7.6, 1.0, (1.84637, 24.6)),
    (60.572, 3.11, (1.61999, 63.7)),  # 10
    (-18.267, 0.2, None),
    (-222.196, 0.1, (1.52972, 42.7)),
    (-226.265, 3.41, (1.713, 53.9)),
    (-15.007, 36.704329, None),
]

ASPHERES = {  # surface: K, A4, A6
    12: (0.0, -4.4999e-05, 8.4551e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7411746B2/table-19")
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
