"""US7602560B2/example-8: miniature camera lens, 3 elements, 2.89 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 2.89 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.86, 0.63, (1.58913, 61.2)),  # 1: stop
    (1.54, 0.3, None),
    (-7.13, 0.51, (1.80518, 25.4)),
    (3.839, 0.2, None),
    (1.623, 0.82, (1.58913, 61.2)),  # 5
    (2.862, 0.3, None),
    (INF, 0.4, (1.51633, 64.1)),
    (INF, 0.183759, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.5832, 3.1248e-01, 4.8248e-01, -1.334e+00, 3.0624e+00, -2.2581e-01, 0.0),
    2: (6.7597, 1.4816e-02, -7.8421e-01, 8.0555e+00, -3.935e+01, 7.2728e+01, 0.0),
    3: (30.0, -3.0893e-01, -7.3004e-01, 4.8842e+00, -1.4599e+01, 3.63e+00, 0.0),
    4: (8.2848, -5.9164e-01, 1.0109e+00, -1.0457e+00, 5.5447e-01, -1.4001e-01, 0.0),
    5: (-8.7543, -3.9437e-01, 2.6391e-01, -5.4467e-03, -5.3116e-02, 1.4349e-02, -6.3186e-04),
    6: (-14.342, -1.2573e-01, -2.03e-02, 2.9277e-02, -1.1223e-02, 1.5708e-03, -4.0279e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7602560B2/example-8")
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
