"""US7411746B2/table-13: camera lens, 9 elements, 21.6 mm. Optiland 0.7.1.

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
    (40.909, 2.95, (1.71628, 53.3)),  # 1: stop
    (145.615, 0.1, None),
    (17.264, 1.1, (1.883, 40.8)),
    (8.178, 7.55, None),
    (72.599, 1.0, (1.69106, 54.3)),  # 5
    (8.991, 4.97, (1.7095, 29.3)),
    (-86.925, 3.65, None),
    (-19.764, 3.1, (1.70629, 40.6)),
    (-8.6, 1.16, (1.81072, 25.8)),
    (INF, 2.92, (1.61693, 60)),  # 10
    (-13.576, 0.1, None),
    (-61.836, 0.1, (1.52972, 42.7)),
    (-111.342, 2.57, (1.77109, 49.8)),
    (-19.155, 36.686438, None),
]

ASPHERES = {  # surface: K, A4, A6
    12: (0.0, -2.3835e-05, -8.7028e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7411746B2/table-13")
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
