"""US8427759B2/example-4: miniature camera lens, 3 elements, 3.621 mm, f/3.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.621 / 3.62

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (0.817, 0.5, (1.5247, 56.2)),
    (1.651, 0.3694, None),
    (-3.006, 0.3, (1.6142, 26)),
    (15.697, 0.7083, None),  # 5
    (1.62, 0.62, (1.6142, 26)),
    (1.38, 0.35, None),
    (INF, 0.3, (1.51633, 64.2)),
    (INF, 0.44, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.9156504, -2.001875e-01, 1.3852e-01, -4.868637e-01, -7.798491e+00, 0.0, 0.0, 0.0),
    3: (-3.106284, 4.166545e-01, -6.22874e-02, 6.554742e+00, -1.423451e+01, 5.774142e+01, 0.0, 0.0),
    4: (22.24686, -6.05712e-01, 2.680953e+00, -1.045722e+01, 2.191227e+01, -1.356551e+01, 0.0, 0.0),
    5: (0.0, -7.601373e-01, 3.334531e+00, -9.723123e+00, 1.683559e+01, -1.50109e+01, 5.837649e+00, 0.0),
    6: (-10.35029, -1.045628e-01, -2.940384e-01, 2.507408e-01, 1.091151e-01, -1.173489e-01, -1.263306e-01, 9.2099e-02),
    7: (-0.1189318, -4.099832e-01, 7.581204e-02, -4.964783e-03, 5.659021e-03, -1.126572e-02, 3.011777e-03, -4.222558e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8427759B2/example-4")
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


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
