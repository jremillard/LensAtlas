"""US7952813B2/table-7: camera lens, 6 elements, 6.3 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 6.3 / 3

ROWS = [  # radius, thickness, (index, Abbe number)
    (23.882, 0.7, (1.7725, 49.6)),  # 1: stop
    (5.84, 1.62, None),
    (8.361, 1.49, (1.632, 23)),
    (14.614, 12.24, None),
    (4.697, 1.77, (1.883, 40.8)),  # 5
    (-9.069, 0.5, (1.76182, 26.5)),
    (15.47, 0.38, None),
    (10.876, 0.59, (1.632, 23)),
    (3.955, 4.23, None),
    (21.862, 1.69, (1.54358, 55.7)),  # 10
    (-16.673, 2.62, None),
    (INF, 0.5, (1.51633, 64.1)),
    (INF, 0.51, None),
    (INF, 0.5, (1.51633, 64.1)),
    (INF, 0.574334, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -9.758e-05, -8.4596e-06, -2.6292e-07, 5.3175e-08),
    4: (0.0, -3.6397e-04, -2.0857e-06, 7.7876e-07, 2.784e-08),
    8: (0.0, -2.353e-03, 1.1651e-03, -6.3739e-04, 9.9856e-05),
    9: (0.0, 1.7509e-03, 1.4398e-03, -6.8857e-04, 1.301e-04),
    10: (0.0, 4.5973e-04, -4.2921e-05, 6.4782e-06, -2.0012e-07),
    11: (0.0, -4.7593e-05, -1.3251e-04, 1.2461e-05, -3.2817e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7952813B2/table-7")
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
