"""US9575289B2/example-2: miniature camera lens, 5 elements, 4.291 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.291 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.445, 0.745, (1.544, 55.9)),  # 1
    (-12.15716, -0.017, None),
    (INF, 0.096, None),  # 3: stop
    (-9.52867, 0.139, (1.634, 23.8)),
    (3.2377, 0.549, None),  # 5
    (11.93721, 0.179, (1.634, 23.8)),
    (10.81758, 0.409, None),
    (-3.39001, 0.781, (1.544, 55.9)),
    (-1.11273, 0.282, None),
    (-4.01045, 0.58, (1.535, 56.3)),  # 10
    (1.86356, 0.457, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.403, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-4.80126, 2.1063101e-01, -1.6197388e-01, 1.6608089e-01, -9.7000722e-02, 2.3475593e-02, -1.3026942e-02, 2.7040941e-03),
    2: (-787.3264, -8.942915e-03, 3.7967568e-02, -1.4456253e-01, 2.9229107e-01, -3.1855376e-01, 1.4249499e-01, -1.4059531e-02),
    4: (-164.2325, 3.198807e-02, 3.4586715e-02, 1.8422717e-01, -6.212181e-01, 8.3484807e-01, -3.8784477e-01, 1.2226571e-02),
    5: (-8.606206, 6.2270148e-02, 5.1859634e-02, 1.648998e-01, -3.0432015e-01, 2.2550255e-01, -6.0428287e-02, 1.4154798e-01),
    6: (-868.8414, -2.6870162e-01, -1.7773117e-01, 2.1408084e-01, -2.5776117e-01, 1.9905442e-01, 6.1949683e-03, -2.8610599e-02),
    7: (-581.1773, -2.1293802e-01, -9.3380452e-02, 1.0968293e-01, -2.4329411e-02, 3.3999086e-02, -1.7183898e-03, -5.8991946e-04),
    8: (4.871018, -1.0110948e-03, 3.3114691e-02, -1.5096235e-01, 2.0086798e-01, -1.0433334e-01, 1.9219898e-02, 4.4010324e-04),
    9: (-4.16121, -1.3666935e-01, 1.1554843e-01, -9.9156376e-02, 4.7450542e-02, -8.3384056e-03, 1.028678e-04, -2.8108462e-05),
    10: (-19.40289, -6.1478923e-02, -7.0679986e-03, 1.0749195e-02, -1.1183943e-03, -2.1266964e-04, 1.5348619e-05, 3.0090091e-06),
    11: (-11.61828, -6.0337544e-02, 1.7634257e-02, -5.8702738e-03, 1.1799303e-03, -1.2373131e-04, 4.5077633e-06, 1.3882324e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9575289B2/example-2")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
