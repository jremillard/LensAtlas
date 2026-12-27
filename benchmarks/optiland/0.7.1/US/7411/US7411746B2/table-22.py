"""US7411746B2/table-22: camera lens, 9 elements, 21.6 mm. Optiland 0.7.1.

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
    (31.807, 2.77, (1.76435, 50.1)),  # 1: stop
    (101.901, 0.58, None),
    (20.842, 1.1, (1.834, 42.8)),
    (8.442, 6.62, None),
    (50.37, 1.0, (1.71963, 54.5)),  # 5
    (7.968, 3.17, (1.74397, 31.2)),
    (-104.347, 3.32, None),
    (-16.22, 4.71, (1.76211, 27.3)),
    (-7.4, 1.0, (1.847, 25.2)),
    (46.49, 3.31, (1.61945, 63.7)),  # 10
    (-18.228, 0.2, None),
    (-343.57, 0.1, (1.52972, 42.7)),
    (-265.439, 3.44, (1.72882, 53.3)),
    (-14.962, 36.704686, None),
]

ASPHERES = {  # surface: K, A4, A6
    12: (0.0, -4.4119e-05, 8.688e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7411746B2/table-22")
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
