"""US7486328B2/example-2: miniature camera lens, 3 elements, 4.6 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.6 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.242, 0.88, (1.5318, 56)),  # 1
    (2.225, 0.16, None),
    (INF, 0.77, None),  # 3: stop
    (-1.048, 0.97, (1.5318, 56)),
    (-0.799, 0.1, None),  # 5
    (-6.598, 0.92, (1.583, 30)),
    (2.518, 0.4, None),
    (INF, 0.5, (1.51633, 64.1)),
    (INF, 0.787049, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.39778, -1.0606e-02, -1.9175e-02, 2.7306e-02, -2.3816e-02, -2.3855e-03),
    2: (8.12693, -3.5169e-02, 2.4396e-01, -9.711e-01, 1.5342e+00, 0.0),
    4: (0.12011, -8.2323e-02, 6.5929e-02, 1.9905e-01, -5.2337e-01, 0.0),
    5: (-2.84738, -2.2769e-01, 1.8732e-01, -9.9226e-02, 2.7805e-02, -5.2996e-03),
    6: (-50.0, 4.7658e-02, -1.5115e-02, 2.918e-03, -3.2491e-04, 1.271e-05),
    7: (-41.6841, -4.9815e-02, 1.3458e-02, -1.9904e-03, 1.5795e-04, -7.8031e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7486328B2/example-2")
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
