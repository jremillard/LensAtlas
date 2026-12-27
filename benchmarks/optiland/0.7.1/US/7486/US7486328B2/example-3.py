"""US7486328B2/example-3: miniature camera lens, 3 elements, 4.2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.2 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.381, 0.81, (1.5318, 56)),  # 1
    (3.554, 0.12, None),
    (INF, 0.81, None),  # 3: stop
    (-1.17, 0.78, (1.5318, 56)),
    (-1.001, 0.1, None),  # 5
    (20.774, 0.83, (1.583, 30)),
    (2.514, 0.2, None),
    (INF, 0.5, (1.51633, 64.1)),
    (INF, 0.1, None),
    (INF, 0.41, (1.51633, 64.1)),  # 10
    (INF, 0.542301, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.67367, 3.2732e-02, 2.5328e-02, 3.8474e-02, -5.8957e-02, 4.3374e-02),
    2: (-1.8211, 6.6061e-03, 1.6858e-01, -2.4869e-01, 2.089e-01, 0.0),
    4: (-0.65333, -6.1183e-02, -2.8052e-01, 5.1501e-01, -4.7375e-01, 0.0),
    5: (-2.0322, -2.7314e-02, 1.3116e-02, -6.4362e-02, 7.952e-02, -2.3834e-02),
    6: (-3.1221, -1.3397e-02, 2.3937e-03, -1.0023e-03, 4.0079e-04, -4.5838e-05),
    7: (-18.323, -7.1356e-02, 2.3212e-02, -6.5192e-03, 8.6438e-04, -3.8382e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7486328B2/example-3")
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
