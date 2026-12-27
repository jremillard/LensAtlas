"""US10012818B2/embodiment-5: miniature camera lens, 7 elements, 8.049 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 8.049 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.30529072, 0.885, (1.544, 55.96)),  # 1
    (30.95744669, 0.1, None),
    (INF, 0.1, None),  # 3: stop
    (3.576069196, 0.4, (1.642, 22.46)),
    (3.287359504, 0.329, None),  # 5
    (14.26399188, 1.013, (1.544, 55.96)),
    (94.21865151, 0.633, None),
    (21.11610239, 1.514, (1.544, 55.96)),
    (-8.04477622, 0.704, None),
    (-1.938561743, 1.27, (1.642, 22.46)),  # 10
    (-2.480648932, 0.1, None),
    (3.641769863, 1.178, (1.544, 55.96)),
    (21.49747043, 0.4, None),
    (-8.363539535, 0.984, (1.642, 22.46)),
    (7.486324683, 0.722, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 2.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (1.986652, 2.201186e-03, -1.082289e-03, 2.523329e-04, -2.406537e-05, -1.700292e-06, 5.404131e-07, -3.653988e-08),
    2: (-60.27976, -5.151943e-03, -2.37493e-03, 1.664812e-03, -4.587267e-04, 6.720246e-05, -5.298068e-06, 1.743994e-07),
    4: (-6.175902, 9.611263e-04, -1.261597e-02, 4.024973e-03, -5.880962e-04, 1.830243e-05, 5.0236e-06, -4.279994e-07),
    5: (-1.266429, -3.894345e-03, -1.04585e-02, 3.333293e-03, -5.48757e-04, 1.088498e-05, 1.024956e-05, -9.617287e-07),
    6: (31.29267, -1.965848e-04, -1.004429e-03, 6.573061e-04, -3.929297e-04, 5.438649e-05, 2.747503e-06, -7.092714e-07),
    7: (89.80644, -1.295724e-02, 5.412967e-04, 2.935661e-04, -1.900772e-04, 4.232669e-05, -4.392266e-06, 1.525152e-07),
    8: (58.80331, -1.35302e-02, -1.352761e-03, 6.733929e-04, -3.458395e-04, 8.203871e-05, -9.824776e-06, 4.821172e-07),
    9: (-27.57844, -1.110143e-02, -1.135278e-03, 5.164696e-04, -2.342322e-04, 4.483909e-05, -3.537831e-06, 9.61061e-08),
    10: (-0.6177085, 2.990708e-02, -8.288945e-03, 2.328941e-03, -5.211066e-04, 8.114513e-05, -6.603515e-06, 2.156607e-07),
    11: (-0.5826743, 4.769899e-03, 1.519768e-03, -6.101871e-04, 1.29918e-04, -1.412489e-05, 7.739658e-07, -1.64347e-08),
    12: (-12.1097, 4.259972e-03, -1.63617e-03, 3.20712e-04, -4.190719e-05, 2.747473e-06, -8.440863e-08, 9.8295e-10),
    13: (-89.16099, -1.467917e-02, 6.10007e-03, -9.837069e-04, 7.971221e-05, -3.599634e-06, 8.705975e-08, -8.7998e-10),
    14: (1.254031, 4.667868e-03, 1.762238e-03, -4.609733e-04, 4.761412e-05, -2.556388e-06, 7.051872e-08, -7.9424e-10),
    15: (-24.45733, 8.250011e-03, -1.601864e-03, 1.39177e-04, -6.769928e-06, 1.870861e-07, -2.755e-09, 1.68e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10012818B2/embodiment-5")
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
