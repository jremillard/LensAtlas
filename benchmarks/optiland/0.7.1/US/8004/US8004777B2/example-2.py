"""US8004777B2/example-2: miniature camera lens, 4 elements, 3.35 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.35 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (2.441, 0.7, (1.5305, 55.7)),
    (-2.339, 0.05, None),
    (3.452, 0.35, (1.632, 23.4)),
    (1.413, 0.55, None),  # 5
    (-2.01, 0.55, (1.5305, 55.7)),
    (-1.102, 0.42, None),
    (2.182, 0.4, (1.5305, 55.7)),
    (0.96, 0.6, None),
    (INF, 0.1, (1.5163, 64.1)),  # 10
    (INF, 0.383286, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-3.66163, -4.45759e-02, -9.4574e-02, 5.92487e-02, -1.30051e-01, 0.0),
    3: (-0.468797, -6.18169e-02, 1.45143e-03, -6.49489e-03, -6.14341e-02, 0.0),
    4: (-21.8627, -7.96184e-03, 7.36841e-02, -6.76132e-03, -5.65109e-03, 0.0),
    5: (-2.33834, 1.70087e-02, 4.88623e-02, -1.26793e-02, 1.92575e-02, 0.0),
    6: (0.697353, 8.1366e-02, -6.2811e-02, 2.02501e-01, -1.28577e-01, 0.0),
    7: (-2.14913, -2.10421e-02, -1.00754e-03, 6.42007e-02, 2.00287e-02, -2.4851e-02),
    8: (-29.8524, -1.67775e-01, 9.01956e-02, -2.80439e-02, 5.60653e-03, -5.04e-04),
    9: (-6.02174, -1.19923e-01, 4.80063e-02, -1.51867e-02, 2.34861e-03, -1.28991e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8004777B2/example-2")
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
