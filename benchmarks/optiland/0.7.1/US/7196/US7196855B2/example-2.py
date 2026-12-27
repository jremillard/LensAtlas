"""US7196855B2/example-2: miniature camera lens, 3 elements, 3.56 mm. Optiland 0.7.1.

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
    (2.935, 1.24, (1.497, 56)),  # 1: stop
    (-1.927, 0.42, None),
    (-0.886, 0.82, (1.583, 30)),
    (-2.596, 0.2, None),
    (1.217, 1.0, (1.497, 56)),  # 5
    (2.107, 1.607277, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.7943, -1.4869e-02, -1.0811e-02, -2.8303e-02, 1.0732e-02, 0.0),
    2: (1.2219, 4.6746e-02, 1.7599e-02, -5.4338e-02, 2.5193e-02, 0.0),
    3: (-3.4812, -2.3751e-02, 7.9632e-02, -5.7217e-02, -8.2616e-03, 1.4117e-02),
    4: (-1.3161, 3.5093e-02, 1.5006e-02, -2.4508e-03, -2.475e-03, 1.027e-03),
    5: (-3.675, 1.5979e-02, -1.1979e-02, 1.0441e-03, -1.2424e-04, -8.4e-06),
    6: (-1.0422, -2.3963e-02, 3.5702e-04, -3.254e-03, 8.9657e-04, -7.7167e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7196855B2/example-2")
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
