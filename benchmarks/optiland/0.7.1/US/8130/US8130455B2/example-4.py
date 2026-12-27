"""US8130455B2/example-4: miniature camera lens, 4 elements, 3.57 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.57 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (1.543, 0.69, (1.5447, 56.2)),
    (80.645, 0.11, None),
    (5.054, 0.37, (1.632, 23.4)),
    (1.793, 0.58, None),  # 5
    (-14.858, 0.81, (1.5447, 56.2)),
    (-1.218, 0.39, None),
    (-4.176, 0.4, (1.5447, 56.2)),
    (1.774, 0.6, None),
    (INF, 0.1, (1.5163, 64.1)),  # 10
    (INF, 0.20989, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.35094, -1.1263e-02, 7.9305e-03, 5.5558e-03, 5.8712e-03, 0.0, 0.0),
    3: (30.0, 1.3368e-02, 7.3622e-02, 1.1057e-01, -6.4125e-02, 0.0, 0.0),
    4: (25.812, -8.4316e-02, 1.2465e-01, -1.4103e-01, 3.3267e-01, -2.9113e-01, 0.0),
    5: (-1.4526, -6.6724e-03, 1.0745e-01, -1.9441e-01, 3.4628e-01, -1.9667e-01, 0.0),
    6: (-11.191, -2.1899e-02, 6.1587e-03, -2.949e-03, 4.072e-03, -6.4209e-03, 0.0),
    7: (-4.6113, -1.155e-01, 8.1022e-02, -2.3158e-02, 1.5907e-02, -6.1492e-03, 0.0),
    8: (1.2673, -1.132e-01, 7.5233e-02, -6.3941e-03, -4.3403e-03, 1.2551e-03, -1.0571e-04),
    9: (-13.449, -1.0126e-01, 4.4625e-02, -1.5411e-02, 3.0024e-03, -1.9975e-04, -4.983e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8130455B2/example-4")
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
