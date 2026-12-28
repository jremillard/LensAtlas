"""US7411746B2/table-1: camera lens, 9 elements, 21.6 mm, f/3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 21.6 / 3.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (32.486, 3.62, (1.6968, 55.5)),  # 1
    (113.238, 0.1, None),
    (20.902, 1.1, (1.804, 46.6)),
    (8.178, 6.75, None),
    (36.561, 1.24, (1.7725, 49.6)),  # 5
    (8.178, 5.67, (1.69895, 30.1)),
    (6403.341, 2.0, None),
    (INF, 2.0, None),  # 8: stop
    (-20.013, 2.59, (1.72916, 54.7)),
    (-8.6, 1.0, (1.74077, 27.8)),  # 10
    (INF, 2.37, (1.62299, 58.2)),
    (-19.142, 0.1, None),
    (-65.119, 0.1, (1.52972, 42.7)),
    (-69.548, 2.68, (1.7725, 49.6)),
    (-14.886, 36.701028, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6
    13: (0.0, -4.1055e-05, -1.2824e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7411746B2/table-1")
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
