"""US7196855B2/example-1: miniature camera lens, 3 elements, 3.56 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.56 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.052, 1.24, (1.5304, 56)),  # 1: stop
    (-2.078, 0.41, None),
    (-0.892, 0.82, (1.583, 30)),
    (-2.639, 0.2, None),
    (1.28, 1.0, (1.5304, 56)),  # 5
    (2.15, 1.617449, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.6816, -1.0491e-02, -3.5682e-02, 2.3898e-02, -3.9391e-02, 0.0),
    2: (1.1166, 1.6224e-02, 1.9824e-02, -5.5354e-02, 1.7107e-02, 0.0),
    3: (-3.2715, -2.7322e-02, 7.3636e-02, -5.9771e-02, -7.7937e-03, 1.5014e-02),
    4: (-1.1677, 3.5006e-02, 1.5424e-02, -2.1565e-03, -2.6532e-03, 1.1001e-03),
    5: (-3.847, 1.4719e-02, -1.2455e-02, 9.7271e-04, -1.1216e-04, 4.4541e-06),
    6: (-1.2236, -2.3884e-02, 5.3684e-04, -3.213e-03, 9.0104e-04, -7.7247e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7196855B2/example-1")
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
