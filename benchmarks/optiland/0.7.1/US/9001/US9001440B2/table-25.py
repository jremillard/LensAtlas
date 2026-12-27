"""US9001440B2/table-25: camera lens, 10 elements, 36 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 36 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-176.109, 1.2, (1.8045, 39.6)),  # 1
    (20.265, 8.9, None),
    (31.798, 3.99, (1.90366, 31.3)),
    (-59.353, 3.2, None),
    (135.253, 5.2, (1.59282, 68.6)),  # 5
    (-14.92, 1.2, (1.56732, 42.8)),
    (685.069, 4.9, None),
    (-18.113, 1.2, (1.68893, 31.2)),
    (35.948, 6.13, (1.497, 81.6)),
    (-27.799, 0.2, None),  # 10
    (-181.208, 3.3, (1.72903, 54)),
    (-27.013, 1.0, None),
    (INF, 2.0, None),  # 13: stop
    (89.593, 1.2, (1.58913, 61.2)),
    (45.865, 6.1, None),  # 15
    (760.641, 2.4, (1.834, 37.3)),
    (-58.786, 0.68, None),
    (-40.508, 1.2, (1.80518, 25.5)),
    (-61.913, 35.998253, None),
]

ASPHERES = {  # surface: K, A4, A6
    12: (0.0, 6.685e-06, 1.953e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9001440B2/table-25")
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
