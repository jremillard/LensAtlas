"""US11971523B2/example-8: miniature camera lens, 8 elements, 4.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.3 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.3576, None),  # 1: stop
    (2.1469, 0.4847, (1.54, 55.9)),
    (6.0921, 0.2575, None),
    (11.0801, 0.2, (1.7, 30.3)),
    (2.5047, 0.0675, None),  # 5
    (3.3596, 0.5823, (1.62, 60.3)),
    (-4.3233, 0.1, None),
    (7.75, 0.2005, (1.61, 61.2)),
    (8.7987, 0.3557, None),
    (-23.1139, 0.2066, (1.7, 30.3)),  # 10
    (54.9565, 0.1667, None),
    (6.516, 0.4563, (1.75, 44.9)),
    (9.5227, 0.5966, None),
    (10.5152, 0.4941, (1.54, 55.9)),
    (9.3663, 0.1949, None),  # 15
    (-4.9495, 0.6865, (1.72, 29.6)),
    (5.0787, 0.1501, None),
    (INF, 0.2, (1.52, 64.2)),
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0138, -2.96e-03, 1.1522e-02, -5.121e-02, 1.0589e-01, -1.3487e-01, 1.0593e-01, -5.003e-02, 1.3057e-02, -1.44e-03),
    3: (5.2241, 5.608e-03, -5.829e-02, 2.0735e-01, -5.2496e-01, 8.1076e-01, -7.7667e-01, 4.4953e-01, -1.4327e-01, 1.9136e-02),
    4: (74.8377, -1.249e-01, 6.8795e-02, -1.3081e-01, 2.447e-01, -3.6743e-01, 3.8843e-01, -2.6232e-01, 1.0017e-01, -1.657e-02),
    5: (0.048, -1.2449e-01, 7.7414e-02, -5.419e-02, -5.457e-02, 1.5253e-01, -1.4538e-01, 7.6793e-02, -2.318e-02, 3.131e-03),
    6: (1.1146, -1.642e-02, 1.878e-02, -8.94e-03, -5.272e-02, 8.2033e-02, -5.649e-02, 2.2815e-02, -5.09e-03, 3.64e-04),
    7: (2.5807, 1.8668e-02, -5.624e-02, 9.7008e-02, -1.316e-01, 1.4181e-01, -1.1427e-01, 6.2551e-02, -1.914e-02, 2.319e-03),
    8: (-2.7681, 6.0548e-02, -7.24e-02, 6.6073e-02, -5.493e-02, 2.0103e-02, 2.459e-03, 3.095e-03, -4.89e-03, 1.248e-03),
    9: (-1.6818, 1.1469e-02, -2.522e-02, 4.8696e-02, -1.2537e-01, 1.8271e-01, -1.7928e-01, 1.1401e-01, -4e-02, 5.698e-03),
    10: (39.6589, -5.205e-02, -1.1854e-01, 3.1185e-01, -5.1835e-01, 6.2201e-01, -5.239e-01, 2.8202e-01, -8.536e-02, 1.0955e-02),
    11: (-70.1651, 3.338e-03, -2.1604e-01, 4.4782e-01, -6.1094e-01, 6.0606e-01, -4.2103e-01, 1.9052e-01, -4.985e-02, 5.736e-03),
    12: (4.7356, 1.9976e-02, -1.1531e-01, 1.1981e-01, -6.139e-02, -2.77e-02, 6.6158e-02, -4.479e-02, 1.4199e-02, -1.78e-03),
    13: (32.3916, -1.365e-02, -3.619e-02, 2.8418e-02, -1.462e-02, -2.98e-03, 8.738e-03, -5.21e-03, 1.403e-03, -1.5e-04),
    14: (35.2848, -7.934e-02, -6.448e-02, 4.1891e-02, -4.359e-02, 4.9356e-02, -3.632e-02, 1.5807e-02, -3.82e-03, 4.01e-04),
    15: (13.8879, 4.525e-03, -5.633e-02, 3.3471e-02, -5.3e-03, -3.81e-03, 2.423e-03, -6.1e-04, 7.57e-05, -3.7e-06),
    16: (-1.7976, -4.93e-03, 1.8742e-02, 1.303e-03, -9.78e-03, 5.75e-03, -1.74e-03, 3.13e-04, -3.2e-05, 1.5e-06),
    17: (-9.4568, -5.061e-02, 2.7456e-02, -1.036e-02, 2.624e-03, -4.6e-04, 5.55e-05, -4.5e-06, 2.19e-07, -4.8e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11971523B2/example-8")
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
