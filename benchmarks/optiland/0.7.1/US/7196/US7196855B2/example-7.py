"""US7196855B2/example-7: miniature camera lens, 3 elements, 4.35 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.35 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.239, 1.1, (1.525, 56)),  # 1: stop
    (-1.997, 0.58, None),
    (-0.876, 0.7, (1.607, 27)),
    (-2.667, 0.52, None),
    (1.576, 1.3, (1.525, 56)),  # 5
    (2.566, 0.4, None),
    (INF, 0.3, (1.51633, 64.1)),
    (INF, 0.2, None),
    (INF, 0.45, (1.51633, 64.1)),
    (INF, 0.514386, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-3.20933, -3.82364e-02, -2.63801e-02, -6.10239e-02, 1.83338e-02, 0.0),
    2: (1.90458, -4.63123e-02, -1.9777e-02, 6.47328e-02, -4.45104e-02, 0.0),
    3: (-2.39028, -2.30131e-01, 2.17675e-01, 1.70144e-01, -3.53937e-01, 1.51751e-01),
    4: (1.7005, -6.05383e-02, 1.25158e-01, -1.4591e-02, -1.18824e-02, 3.53296e-03),
    5: (-5.22303, -3.24548e-02, 4.8332e-03, 2.0298e-04, -2.19007e-04, 1.07363e-05),
    6: (-1.26552, -5.77008e-02, 7.93873e-03, -1.12663e-03, 1.17517e-04, -9.43985e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7196855B2/example-7")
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
