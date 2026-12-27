"""US7411746B2/table-16: camera lens, 9 elements, 21.6 mm. Optiland 0.7.1.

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
    (37.707, 2.8, (1.7, 56.5)),  # 1: stop
    (156.586, 0.1, None),
    (24.702, 1.1, (1.83481, 42.7)),
    (9.6, 8.8, None),
    (40.676, 1.0, (1.713, 53.9)),  # 5
    (8.6, 3.39, (1.71879, 29)),
    (-109.468, 4.0, None),
    (-13.645, 2.84, (1.73258, 50.5)),
    (-8.178, 1.0, (1.80482, 25.4)),
    (INF, 3.19, (1.59851, 59.7)),  # 10
    (-16.989, 0.2, None),
    (-134.928, 0.1, (1.52972, 42.7)),
    (-94.797, 2.78, (1.7725, 49.6)),
    (-15.434, 36.708157, None),
]

ASPHERES = {  # surface: K, A4, A6
    12: (0.0, -4.7266e-05, -1.0789e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7411746B2/table-16")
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
