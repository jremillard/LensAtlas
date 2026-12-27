"""US7474478B2/example-8: miniature camera lens, 4 elements, 4.67 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.67 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.49, 1.03, (1.5318, 56)),  # 1: stop
    (-4.97, 0.1, None),
    (11.11, 0.56, (1.63219, 23.4)),
    (1.98, 0.66, None),
    (-14.02, 1.16, (1.5318, 56)),  # 5
    (-1.52, 0.1, None),
    (4.41, 0.74, (1.5318, 56)),
    (1.28, 0.6, None),
    (INF, 0.3, (1.51633, 64.1)),
    (INF, 0.803913, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.188507, -8.78966e-03, 7.44883e-03, -1.37491e-02, 5.61078e-03, 0.0),
    2: (-8.0501, 3.48385e-03, -5.87918e-03, 7.00736e-03, -5.10709e-03, 0.0),
    3: (-10.6883, -3.89002e-02, 8.35464e-03, 1.56862e-02, -8.99781e-03, 0.0),
    4: (-1.58996, -2.77053e-02, 1.21198e-02, 4.06236e-03, -3.95199e-04, -7.56156e-04),
    5: (-27.8548, 4.66062e-02, -2.5674e-02, 8.48231e-03, -1.05148e-03, 2.81794e-05),
    6: (-5.11978, -2.24273e-02, 1.17612e-02, -3.12676e-03, 1.28832e-03, -1.76056e-04),
    7: (-0.452158, -8.86045e-02, 1.78156e-02, -7.67204e-04, -9.87391e-05, 7.38922e-06),
    8: (-5.90232, -5.47157e-02, 1.16509e-02, -1.98266e-03, 2.01349e-04, -8.49779e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7474478B2/example-8")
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
