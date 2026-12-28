"""US11215796B2/table-5: miniature camera lens, 5 elements, 3.67 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.67 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.4494, None),  # 1: stop
    (1.4171, 0.6222, (1.5, 81.6)),
    (6.1293, 0.1352, None),
    (6.4985, 0.2, (1.82, 24.1)),
    (3.6556, 0.3879, None),  # 5
    (-16.6572, 0.5265, (1.54, 56.1)),
    (-5.4332, 0.5539, None),
    (7.0915, 0.5315, (1.54, 56.1)),
    (-4.511, 0.5214, None),
    (9.5622, 0.224, (1.54, 55.7)),  # 10
    (1.1582, 0.3309, None),
    (INF, 0.11, (1.52, 64.2)),
    (INF, 0.1964, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.1318, 9.3956e-03, -2.1713e-02, 1.6294e-01, -5.3067e-01, 9.9467e-01, -1.0745e+00, 6.2388e-01, -1.5448e-01, 0.0),
    3: (32.3832, -8.2152e-02, 5.6017e-02, -2.5359e-01, 1.3734e+00, -4.3951e+00, 8.0459e+00, -8.5461e+00, 4.8922e+00, -1.1743e+00),
    4: (36.1029, -1.2609e-01, 1.5993e-01, -1.6434e-01, 4.3389e-01, -9.1075e-01, 9.9971e-01, -5.279e-01, 1.0072e-01, 0.0),
    5: (9.2164, -7.538e-02, 1.2666e-01, 1.4704e-01, -8.0541e-01, 2.0923e+00, -3.0254e+00, 2.3177e+00, -6.7079e-01, 0.0),
    6: (72.2586, -1.0523e-01, 5.6225e-02, -5.4061e-01, 2.4334e+00, -6.5876e+00, 1.0788e+01, -1.0458e+01, 5.4711e+00, -1.1521e+00),
    7: (14.1959, -8.4062e-02, -3.8481e-02, 1.6426e-01, -5.388e-01, 1.0972e+00, -1.3694e+00, 1.0259e+00, -4.2502e-01, 7.5865e-02),
    8: (-0.0162, 2.1676e-03, -6.6311e-02, 7.4681e-03, 7.4559e-02, -1.5243e-01, 1.3892e-01, -6.7316e-02, 1.6785e-02, -1.6798e-03),
    9: (0.5055, 8.5498e-02, -1.2073e-01, 1.0583e-01, -8.8869e-02, 4.4728e-02, -1.1189e-02, 1.1085e-03, 2.4434e-05, -8.3304e-06),
    10: (-64.7681, -6.1121e-01, 6.3352e-01, -5.1261e-01, 2.8725e-01, -1.0163e-01, 2.2356e-02, -2.9799e-03, 2.2105e-04, -7.0202e-06),
    11: (-7.5811, -2.3842e-01, 2.1873e-01, -1.4246e-01, 6.1892e-02, -1.747e-02, 3.1531e-03, -3.5247e-04, 2.2359e-05, -6.1847e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11215796B2/table-5")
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
