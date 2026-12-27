"""US7474478B2/example-9: miniature camera lens, 4 elements, 4.68 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.68 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.77, 1.14, (1.59201, 67)),  # 1: stop
    (-5.14, 0.1, None),
    (13.09, 0.56, (1.63219, 23.4)),
    (2.0, 0.66, None),
    (-19.24, 1.25, (1.5318, 56)),  # 5
    (-1.5, 0.1, None),
    (5.05, 0.76, (1.5318, 56)),
    (1.24, 0.53, None),
    (INF, 0.3, (1.51633, 64.1)),
    (INF, 0.740258, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.135559, -9.21985e-03, 7.15308e-03, -1.47414e-02, 5.88636e-03, 0.0),
    2: (-4.42529, 6.05381e-04, -7.46532e-03, 6.78094e-03, -5.14924e-03, 0.0),
    3: (-19.0054, -3.93194e-02, 8.67095e-03, 1.53699e-02, -9.49086e-03, 0.0),
    4: (-1.47471, -2.66788e-02, 1.13485e-02, 3.82194e-03, -3.53742e-04, -6.91958e-04),
    5: (-7.44333, 4.67771e-02, -2.54744e-02, 8.50262e-03, -1.05785e-03, 2.32431e-05),
    6: (-5.01149, -2.22566e-02, 1.12925e-02, -3.158e-03, 1.29641e-03, -1.72768e-04),
    7: (-0.386979, -8.87656e-02, 1.78098e-02, -7.94876e-04, -1.01536e-04, 7.47826e-06),
    8: (-5.53854, -5.54412e-02, 1.15708e-02, -1.96871e-03, 1.99122e-04, -9.10669e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7474478B2/example-9")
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
