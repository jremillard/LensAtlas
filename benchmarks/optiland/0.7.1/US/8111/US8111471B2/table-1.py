"""US8111471B2/table-1: miniature camera lens, 5 elements, 2.74 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 2.74 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.861, 0.25, (1.514, 58.1)),  # 1: stop
    (INF, 0.3, (1.6492, 29.9)),
    (INF, 0.05, (1.514, 58.1)),
    (1.821, 0.493, None),
    (-1.314, 0.465, (1.5264, 53.8)),  # 5
    (-1.344, 0.406, None),
    (1.542, 0.083, (1.514, 58.1)),
    (INF, 0.3, (1.474, 56.4)),
    (INF, 0.127, (1.514, 58.1)),
    (0.955, 0.265, None),  # 10
    (INF, 0.3, (1.5163, 64.1)),
    (INF, 0.168938, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.4487, -3.1844e-02, -6.3134e-03, -3.6913e-01, 6.1429e-01, 0.0, 0.0),
    4: (8.8269, 9.1256e-02, 2.5991e-01, -1.5519e+00, 9.6274e+00, 0.0, 0.0),
    5: (1.1098, -4.8314e-01, -3.6282e-01, -4.5625e-02, 2.5632e+00, -3.6783e+01, 9.6597e+01),
    6: (1.3715, -5.0337e-01, 8.2425e-01, -9.1265e-01, 1.589e-01, 9.8458e-01, 6.2717e-01),
    7: (-12.236, -5.4692e-01, 3.3789e-01, -6.7237e-03, -5.0642e-02, 1.197e-02, 0.0),
    10: (-5.7937, -1.9051e-01, 8.5532e-02, -4.5603e-02, 1.6487e-02, -2.3766e-03, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8111471B2/table-1")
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
