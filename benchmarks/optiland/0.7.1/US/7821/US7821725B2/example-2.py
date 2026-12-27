"""US7821725B2/example-2: camera lens, 4 elements, 2.93 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 2.93 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.934, 0.25, (1.513, 55)),  # 1
    (INF, 0.35, (1.47, 65)),  # 2: stop
    (INF, 0.05, (1.59, 30)),
    (1.785, 0.99, None),
    (1.664, 0.14, (1.567, 38)),  # 5
    (INF, 0.3, (1.47, 65)),
    (INF, 0.16, (1.567, 38)),
    (1.4, 0.2, None),
    (INF, 0.5, (1.5163, 64)),
    (INF, 0.3, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.28921, 1.0354e-02, 1.3115e+00, -1.1154e+01, 5.907e+01, -1.6371e+02, 1.8515e+02),
    4: (8.4365, -2.9409e-02, 1.4598e+00, -7.5399e+00, -7.9715e+00, 1.5651e+02, -3.3784e+02),
    5: (-23.616, 1.4685e-01, -6.4975e-01, 8.5785e-01, -5.6879e-01, 1.5928e-01, -9.3708e-03),
    8: (-10.418, 2.3581e-02, -1.5025e-01, 7.9662e-02, -3.5254e-03, -1.2075e-02, 2.9288e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7821725B2/example-2")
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
