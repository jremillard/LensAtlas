"""US7602560B2/example-4: miniature camera lens, 3 elements, 2.84 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 2.84 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.881, 0.59, (1.5318, 56)),  # 1: stop
    (1.492, 0.36, None),
    (7.302, 0.5, (1.583, 30)),
    (1.68, 0.2, None),
    (1.189, 0.81, (1.5318, 56)),  # 5
    (2.207, 0.3, None),
    (INF, 0.4, (1.51633, 64.1)),
    (INF, 0.195994, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.8179, 3.3484e-01, 6.4428e-01, -4.3931e+00, 1.9161e+01, -2.8148e+01),
    2: (1.0945, 1.5009e-01, 1.1935e+00, -6.9791e+00, 3.7606e+01, -5.026e+01),
    3: (25.634, -4.2945e-01, 1.0353e+00, -3.1071e+00, 3.9021e+00, -1.2854e+00),
    4: (-30.011, -3.0045e-01, 5.8608e-01, -8.5778e-01, 6.4385e-01, -1.9768e-01),
    5: (-9.3281, -2.2896e-01, 1.3145e-01, -4.5937e-02, -1.2399e-02, 5.5338e-03),
    6: (-13.727, -8.4177e-02, -2.12e-02, 1.2202e-02, -9.744e-04, -9.6373e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7602560B2/example-4")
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
