"""US9690073B2/embodiment-5: three-element f/2.46 miniature camera lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618
OBJECT = 600.0
EPD = 1.34 / 2.46
HALF_FIELD = 38.834

PLASTIC = (1.535, 56.05)

ROWS = [  # radius, thickness, glass, k, A4 to A20
    (INF, 0.102, None),
    (INF, -0.08312, None),
    (0.49281, 0.2905, PLASTIC, 0.0201824, 2.73779e-01, -1.74068e+01, 1.22816e+03, -3.35987e+04, 4.95528e+05, -3.90842e+06, 1.30544e+07, 0, 0),
    (1.06545, 0.21304, None, 9.55965, 9.36063e-01, 6.83878e+00, -9.31427e+02, 3.32362e+04, -5.79704e+05, 4.95867e+06, -1.6327e+07, 0, 0),
    (-0.96594, 0.2424, PLASTIC, -44.102, -3.97557e+00, 2.79159e+01, 1.39349e+03, -5.27979e+04, 7.72144e+05, -5.01063e+06, 3.64087e+06, 1.14092e+08, -4.19185e+08),
    (-0.45709, 0.03527, None, -12.3809, -9.99887e+00, 1.81093e+02, -2.00026e+03, 1.50954e+04, -7.0687e+04, 1.84693e+05, -2.22351e+05, 3.64341e+04, 8.63213e+04),
    (16.05009, 0.29395, PLASTIC, -15353, -2.47339e+00, 1.54556e+01, -5.09297e+01, 1.29379e+02, -2.55156e+02, 2.71245e+02, -6.02299e+01, -6.24963e+01, -2.79496e+00),
    (0.64146, 0.109, None, -6.45641, -2.76537e+00, 1.48443e+01, -6.18536e+01, 1.6743e+02, -2.67187e+02, 1.81948e+02, 9.99102e+01, -2.46729e+02, 1.15666e+02),
    (INF, 0.21, None),
    (INF, 0.237, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(rows, stop, epd, distance=INF):
    lens = Optic("US9690073B2/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        extra = {}
        if shape:
            conic, *terms = shape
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
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=HALF_FIELD)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {"f": value(build(ROWS, 2, EPD, OBJECT).paraxial.f2())}
for number, first in enumerate((2, 4, 6), start=1):  # position in ROWS
    element = build(ROWS[first : first + 2], 1, 0.1)
    out[f"f_element{number}"] = value(element.paraxial.f2())
print(json.dumps(out))
