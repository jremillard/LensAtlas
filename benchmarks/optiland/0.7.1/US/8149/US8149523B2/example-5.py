"""US8149523B2/example-5: miniature camera lens, 4 elements, 3.92 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.92 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (1.884, 0.571, (1.5342, 54.4)),
    (-6201.2, 0.05, None),
    (2.448, 0.35, (1.9227, 18.9)),
    (1.543, 0.7, None),  # 5
    (-22.525, 1.042, (1.5305, 55.7)),
    (-1.901, 0.556, None),
    (1.852, 0.446, (1.5305, 55.7)),
    (0.943, 0.55, None),
    (INF, 0.145, (1.5163, 64.1)),  # 10
    (INF, 0.442761, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.25715, 8.0702e-03, -1.069e-02, 4.1641e-02, -3.1403e-02, 0.0),
    3: (15.0, 1.2093e-02, 6.9916e-02, -3.9289e-02, 2.897e-02, -2.1737e-02),
    4: (-4.2222, -1.7581e-02, 2.3599e-02, 2.3478e-02, -2.3496e-02, 0.0),
    5: (-1.8064, -8.0067e-03, 2.0425e-02, -3.2009e-04, 3.2502e-02, -2.5815e-02),
    6: (15.0, -6.5225e-03, 3.0881e-02, -2.4496e-02, 1.1007e-02, -1.8578e-03),
    7: (-0.47382, -2.6558e-03, 2.0616e-02, -2.465e-03, 1.5783e-03, -3.8403e-04),
    8: (-19.665, -1.4241e-01, 4.6701e-02, -6.2757e-03, 3.8048e-04, -7.5131e-06),
    9: (-5.4601, -6.1029e-02, 1.476e-02, -2.8171e-03, 3.2434e-04, -1.437e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8149523B2/example-5")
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
