"""US9519121B2/example-2: five-element wide-angle lens with odd aspheres. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618
EPD = 1.432 / 2.39
HALF_FIELD = 107.5

L1 = (1.7725, 49.6)
L2 = L5 = (1.53391, 55.89)
L3 = L4 = (1.61399, 25.53)

ROWS = [  # radius, thickness, glass, K, A4 to A8 (with the odd powers)
    (8.45367, 0.82253, L1),
    (2.6, 1.3645, None),
    (-28.48387, 0.74546, L2, -1, -1.8693147e-02, -6.5625976e-03, -3.1144713e-03, 2.7267752e-03, 4.9089476e-04),
    (0.80053, 0.50001, None, -1, 7.7369539e-02, -4.9394191e-02, -5.8130538e-02, 8.0531925e-02, -1.2329856e-02),
    (1.11787, 1.12792, L3, -1, 9.3204448e-03, 6.5227146e-02, -3.0858975e-02, 4.8740497e-03, 3.2680061e-02),
    (11.03378, 0.14697, None, -1, -1.5671249e-01, -1.024646e-02, 1.9606116e-01, 5.1186714e-02, -1.106153e-01),
    (INF, 0.06055, None),
    (2.04821, 0.29999, L4, -1, -2.4892946e-01, -8.7580422e-02, -4.0598764e-02, 1.0092485e+00, -1.2587601e+00),
    (0.75, 1.79999, L5, -2, 0, 0, 0, 0, 0),
    (-1.79076, 1.77071, None, -1, -2.5530602e-02, 1.1112599e-02, 2.2834545e-02, -9.9586217e-03, -1.4550151e-02),
    (INF, 0.8, (1.5168, 64.2)),
    (INF, 0.04857, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9519121B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass, *shape) in enumerate(ROWS, start=1):
    extra = {}
    if shape:
        conic, *terms = shape
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],
        }  # starts with r^1
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        is_stop=i == 7,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(D, is_primary=True)

print(json.dumps({"f": value(lens.paraxial.f2())}))
