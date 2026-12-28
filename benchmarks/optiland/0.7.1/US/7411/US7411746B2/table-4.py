"""US7411746B2/table-4: camera lens, 9 elements, 21.6 mm, f/3.3. Optiland 0.7.1.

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
    (37.756, 2.8, (1.70469, 55.3)),  # 1
    (157.205, 0.1, None),
    (24.898, 1.1, (1.83481, 42.7)),
    (9.6, 9.0, None),
    (39.478, 1.0, (1.713, 53.9)),  # 5
    (8.945, 3.31, (1.71918, 28.7)),
    (-131.43, 2.06, None),
    (INF, 2.04, None),  # 8: stop
    (-13.854, 2.79, (1.71192, 54.5)),
    (-8.792, 1.01, (1.80518, 25.4)),  # 10
    (INF, 3.05, (1.60062, 62.4)),
    (-17.049, 0.27, None),
    (-136.3, 0.1, (1.52972, 42.7)),
    (-126.0, 2.68, (1.7725, 49.6)),
    (-15.494, 36.703786, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6
    13: (0.0, -4.7288e-05, -9.1638e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7411746B2/table-4")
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
