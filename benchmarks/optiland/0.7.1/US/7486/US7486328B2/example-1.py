"""US7486328B2/example-1: miniature camera lens, 3 elements, 4.59 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.59 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.27, 0.89, (1.5318, 56)),  # 1
    (2.656, 0.17, None),
    (INF, 0.7, None),  # 3: stop
    (-1.111, 0.95, (1.5318, 56)),
    (-0.97, 0.1, None),  # 5
    (-6.226, 1.04, (1.583, 30)),
    (5.324, 0.4, None),
    (INF, 0.5, (1.51633, 64.1)),
    (INF, 0.730103, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.2484, -4.2007e-03, -2.2611e-02, 5.2981e-02, -6.1151e-02, 2.7607e-02, 0.0),
    2: (8.5303, -2.7643e-02, 7.8486e-02, -5.1101e-02, -1.0351e-01, 0.0, 0.0),
    4: (0.87905, -5.584e-02, 3.4312e-01, -6.7005e-01, 3.3032e-01, 0.0, 0.0),
    5: (-2.6574, -1.1663e-01, 1.2938e-01, -9.6241e-02, 2.6012e-02, -2.6779e-03, 0.0),
    6: (-50.0, 5.1573e-02, -2.0672e-02, 4.4783e-03, -4.9205e-04, 1.4126e-05, 4.0708e-08),
    7: (-50.0, -6.6118e-02, 2.2108e-02, -4.5835e-03, 4.9515e-04, -1.5855e-05, -1.3048e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7486328B2/example-1")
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
