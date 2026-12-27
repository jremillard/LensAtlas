"""US8558939B2/example-6: miniature camera lens, 3 elements, 3.62 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2  # not given in the patent
EPD = 3.62 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.05, None),  # 1
    (INF, -0.23, None),  # 2: stop
    (1.031, 0.66, (1.5802, 56.3)),
    (1.882, 0.58, None),
    (-2.097, 0.4, (1.8047, 24.3)),  # 5
    (-2.27, 0.7, None),
    (7.62, 0.54, (1.5802, 56.3)),
    (2.586, 0.18, None),
    (INF, 0.15, (1.5139, 60.7)),
    (INF, 0.1, None),  # 10
    (INF, 0.5, (1.4692, 61.7)),
    (INF, 0.12, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-0.12989, 3.5854e-02, 8.1004e-02, -1.8889e-02, 1.9757e-01, -2.7042e-01, 4.6853e-01, 0.0),
    4: (6.9301, 3.334e-02, -6.6075e-02, 4.2942e-01, -3.6034e-01, -2.0868e+00, 5.9938e+00, 0.0),
    5: (-14.263, -3.1713e-01, 2.8982e-01, -4.618e-01, -3.7387e-01, -3.5973e-01, 5.8538e+00, -7.5098e+00),
    6: (-4.4822, -8.5434e-02, 6.9014e-02, -4.2386e-02, 8.8534e-03, 2.3549e-02, 9.0293e-02, -8.8386e-02),
    7: (-50.0, -1.5163e-01, 4.0238e-02, -2.5854e-03, 1.4934e-03, 5.404e-05, -2.8551e-04, 4.4231e-05),
    8: (-6.6972, -1.0839e-01, 2.7237e-02, -1.0388e-02, 1.9397e-03, 1.5579e-04, -1.2433e-04, 1.5264e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8558939B2/example-6")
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
