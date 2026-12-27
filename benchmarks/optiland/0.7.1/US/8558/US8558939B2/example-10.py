"""US8558939B2/example-10: miniature camera lens, 3 elements, 3.73 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2  # not given in the patent
EPD = 3.73 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.05, None),  # 1
    (INF, -0.19, None),  # 2: stop
    (1.206, 0.68, (1.5831, 59.4)),
    (3.827, 0.47, None),
    (-1.729, 0.55, (1.8136, 25.7)),  # 5
    (-1.973, 0.68, None),
    (-1004.41, 0.67, (1.5831, 59.4)),
    (2.909, 0.16, None),
    (INF, 0.21, (1.5163, 64.1)),
    (INF, 0.18, None),  # 10
    (INF, 0.5, (1.4714, 65.2)),
    (INF, 0.11, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.28959, -1.7591e-02, 7.7145e-02, -4.4389e-01, 1.3796e+00, -2.2317e+00, 1.4565e+00, 0.0),
    4: (-3.8099, 2.5962e-02, 2.5384e-01, -1.6313e+00, 6.0109e+00, -1.0689e+01, 7.1748e+00, 0.0),
    5: (-1.0734, -4.7904e-02, -2.2624e-01, 1.6186e+00, -4.3041e+00, 3.9289e+00, 2.6505e+00, -6.679e+00),
    6: (-13.882, -1.8659e-01, 3.2159e-01, -2.2103e-01, 2.3968e-01, -9.4366e-02, -3.7659e-02, 3.1613e-02),
    7: (50.0, -1.6988e-01, 4.9367e-02, 1.1698e-02, -1.3399e-02, 1.3161e-03, 2.537e-03, -7.1366e-04),
    8: (-1.2842, -1.601e-01, 6.2002e-02, -2.3888e-02, 3.9668e-03, 5.0295e-04, -3.3471e-04, 4.0185e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8558939B2/example-10")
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
