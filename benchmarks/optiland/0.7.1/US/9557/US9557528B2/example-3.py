"""US9557528B2/example-3: miniature camera lens, 5 elements, 3.66 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.66 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.06, None),  # 1: stop
    (1.72, 0.57, (1.5447, 56.2)),
    (-9.054, 0.08, None),
    (-33.924, 0.27, (1.6347, 23.9)),
    (3.178, 0.29, None),  # 5
    (5.525, 0.48, (1.5447, 56.2)),
    (INF, 0.56, None),
    (-6.135, 0.5, (1.5447, 56.2)),
    (-1.134, 0.22, None),
    (-1.606, 0.51, (1.5318, 56)),  # 10
    (2.665, 0.85, None),
]

ASPHERES = {  # surface: K, A2, A4, ... A16
    1: (0.0, -4.24e+00, 1.8e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-0.75132, 0.0, -1.6106e-02, -7.4358e-03, -1.4477e-01, 1.8711e-01, -1.7476e-01, 0.0, 0.0),
    3: (30.0, 0.0, -7.4079e-02, 7.574e-02, -2.5801e-01, 1.3961e-01, 0.0, 0.0, 0.0),
    4: (-30.0, 0.0, -2.492e-02, 2.4525e-01, -4.1253e-01, 2.6638e-01, 0.0, 0.0, 0.0),
    5: (-29.129, 0.0, 1.0348e-01, 6.9009e-02, 2.7019e-03, -1.0666e-01, 9.5099e-02, 0.0, 0.0),
    6: (-30.0, 0.0, -1.1318e-01, 6.1724e-02, -4.1786e-02, 4.0932e-02, 6.8663e-02, -4.468e-02, 0.0),
    7: (0.0, 0.0, -1.1322e-01, 1.2944e-02, -1.9284e-02, 1.1119e-02, 1.0976e-02, 1.2316e-02, -2.3129e-03),
    8: (-30.0, 0.0, -8.107e-02, 1.2107e-02, 5.7044e-03, -2.7163e-02, 3.1239e-03, 7.8774e-03, -2.1597e-03),
    9: (-4.2975, 0.0, -6.9868e-02, 7.6015e-02, -1.5567e-02, -1.6435e-03, 3.4413e-04, 1.6006e-04, -3.6705e-05),
    10: (-7.3593, 0.0, -8.0461e-02, 3.0333e-02, 1.1607e-03, -1.0572e-03, -9.4938e-05, 3.4068e-05, -5.6844e-07),
    11: (-28.203, 0.0, -4.6691e-02, 9.9459e-03, -3.0392e-03, 5.2059e-04, -3.2382e-05, -7.8153e-06, 1.249e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9557528B2/example-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [*terms],  # starts with r^2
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
