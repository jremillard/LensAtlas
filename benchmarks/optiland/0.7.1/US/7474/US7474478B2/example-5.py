"""US7474478B2/example-5: miniature camera lens, 4 elements, 5.6 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 5.6 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.0, 0.9, (1.5318, 56)),  # 1: stop
    (-6.861, 0.22, None),
    (38.621, 0.6, (1.583, 30)),
    (2.2, 0.48, None),
    (8.96, 1.18, (1.5318, 56)),  # 5
    (-5.317, 0.85, None),
    (2.002, 0.8, (1.583, 30)),
    (1.468, 1.0, None),
    (INF, 0.5, (1.51633, 64.1)),
    (INF, 0.53398, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (2.1142, -1.3617e-02, -4.1576e-04, -2.4738e-03, 0.0, 0.0),
    2: (-18.021, 2.5791e-03, 4.2206e-03, 0.0, 0.0, 0.0),
    3: (-30.0, -3.3586e-02, 2.3989e-02, -2.9572e-03, 0.0, 0.0),
    4: (-5.0496, 2.4338e-03, 4.5761e-03, 1.5776e-04, 0.0, 0.0),
    5: (10.684, 1.0906e-02, -1.8658e-03, -1.9652e-04, 0.0, 0.0),
    6: (-2.302, -1.6615e-02, 1.2038e-02, -1.495e-03, -9.9888e-05, 1.4589e-05),
    7: (-4.8161, -4.8878e-02, 6.5756e-03, -1.3355e-04, -4.8104e-05, 2.6638e-06),
    8: (-4.0439, -3.3055e-02, 4.3797e-03, -3.9133e-04, 2.0824e-05, -6.2316e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7474478B2/example-5")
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
