"""US8004777B2/example-4: miniature camera lens, 4 elements, 4.32 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.32 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (2.478, 0.62, (1.5305, 55.7)),
    (-5.648, 0.05, None),
    (2.196, 0.35, (1.632, 23.4)),
    (1.285, 0.5, None),  # 5
    (-3.847, 0.53, (1.5305, 55.7)),
    (-2.023, 1.29, None),
    (2.379, 0.45, (1.5305, 55.7)),
    (1.298, 0.55, None),
    (INF, 0.145, (1.5163, 64.1)),  # 10
    (INF, 0.385498, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.519345, -9.95441e-03, -3.70079e-02, 3.18913e-02, -2.41371e-02, 0.0),
    3: (-14.982, -2.50549e-02, 2.1801e-02, -1.73279e-02, -5.35663e-03, 0.0),
    4: (-7.43881, -7.1149e-03, 2.54373e-02, 8.08177e-03, -6.87053e-03, 0.0),
    5: (-2.51309, 5.60764e-03, 2.43503e-02, 1.39954e-02, -8.39252e-03, 0.0),
    6: (-0.383212, 3.71992e-02, 4.50174e-02, 3.12756e-02, -2.43267e-02, 0.0),
    7: (-1.97948, 1.13576e-02, 2.44582e-02, 2.73189e-02, 5.77074e-03, -8.90552e-03),
    8: (-22.1858, -1.07862e-01, 3.37516e-02, -5.9066e-03, 6.70129e-04, -3.5435e-05),
    9: (-6.65018, -6.78815e-02, 1.60488e-02, -3.05089e-03, 3.11376e-04, -1.1992e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8004777B2/example-4")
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
