"""US7411746B2/table-10: camera lens, 9 elements, 21.6 mm. Optiland 0.7.1.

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
    (34.013, 3.0, (1.65123, 50.7)),  # 1: stop
    (140.405, 0.1, None),
    (19.461, 1.1, (1.883, 40.8)),
    (8.178, 6.91, None),
    (61.28, 1.12, (1.62216, 57.4)),  # 5
    (8.991, 3.81, (1.68167, 29.9)),
    (-70.997, 3.5, None),
    (-17.683, 4.64, (1.71853, 37.9)),
    (-8.6, 1.0, (1.80474, 25.3)),
    (INF, 2.71, (1.60388, 60.6)),  # 10
    (-14.186, 0.1, None),
    (-72.209, 0.1, (1.52972, 42.7)),
    (-63.226, 2.37, (1.7725, 49.7)),
    (-18.311, 36.694355, None),
]

ASPHERES = {  # surface: K, A4, A6
    12: (0.0, -2.918e-05, -7.9849e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7411746B2/table-10")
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
