"""US10656383B2/embodiment-5: wide-angle lens, 6 elements, 2.9 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.9 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (-46.898, 0.35, (1.544, 56)),  # 1
    (-3.282, 0.011, None),
    (INF, 0.039, None),  # 3: stop
    (1.862, 0.282, (1.671, 19.5)),
    (1.453, 0.356, None),  # 5
    (6.777, 0.95, (1.544, 56)),
    (-1.924, 0.359, None),
    (-1.046, 0.32, (1.66, 20.4)),
    (-1.772, 0.05, None),
    (2.816, 0.726, (1.544, 56)),  # 10
    (72.667, 0.244, None),
    (0.98, 0.34, (1.544, 56)),
    (0.694, 0.6, None),
    (INF, 0.19, (1.517, 64.2)),
    (INF, 0.063, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-90.0, 2.4427e-02, -8.3444e-02, 1.4813e-01, -1.8325e-01, 1.1016e-01, -2.7155e-02, 0.0),
    2: (-47.698, -1.3687e-01, 3.7052e-01, -6.7775e-01, 6.7259e-01, -3.5415e-01, 7.5709e-02, 0.0),
    4: (-15.733, 8.5531e-02, -1.416e-01, 1.1232e-01, -8.6892e-02, 5.968e-03, 3.3332e-03, 0.0),
    5: (-4.6972, -8.8359e-02, 1.5908e-01, -2.3114e-01, 1.6819e-01, -7.3006e-02, 1.6587e-02, 0.0),
    6: (-23.485, -5.006e-02, 1.468e-01, -5.3347e-01, 9.7924e-01, -1.0479e+00, 5.7871e-01, -1.2369e-01),
    7: (-3.3369, -1.4582e-01, 1.4598e-01, -1.1278e-01, -9.665e-02, 2.1298e-01, -1.3309e-01, 2.8634e-02),
    8: (-1.3355, -2.0585e-01, 1.0868e+00, -1.9064e+00, 1.8494e+00, -1.0179e+00, 2.9881e-01, -3.6559e-02),
    9: (-2.535, -1.6625e-01, 5.2965e-01, -7.1272e-01, 5.408e-01, -2.2747e-01, 4.9926e-02, -4.4908e-03),
    10: (0.86527, 7.6264e-02, -1.3789e-01, 9.196e-02, -5.1399e-02, 1.9081e-02, -3.899e-03, 3.241e-04),
    11: (-90.0, 2.3216e-01, -1.6637e-01, 5.8381e-02, -1.1989e-02, 1.4039e-03, -8.1358e-05, 1.4264e-06),
    12: (-3.8848, -1.378e-01, 2.5192e-02, 1.7859e-03, -1.2521e-03, 1.8961e-04, -1.2311e-05, 2.4473e-07),
    13: (-2.7738, -1.3285e-01, 5.9067e-02, -1.9046e-02, 3.8506e-03, -4.6059e-04, 3.0449e-05, -8.7234e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10656383B2/embodiment-5")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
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
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
