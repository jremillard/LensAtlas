"""US11194128B2/embodiment-5: wide-angle lens, 7 elements, 3.98 mm, f/2.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.98 / 2.33

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.712, 0.462, (1.582, 30.2)),  # 1
    (3.601, 0.262, None),
    (27.317, 0.25, (1.669, 19.4)),
    (11.017, 0.029, None),
    (INF, 0.118, None),  # 5: stop
    (-28.151, 0.493, (1.544, 56)),
    (-2.181, -0.064, None),
    (INF, 0.112, None),
    (6.785, 0.3, (1.669, 19.4)),
    (3.31, 0.318, None),  # 10
    (100.0, 0.424, (1.582, 30.2)),
    (-344.737, 0.518, None),
    (-2.057, 1.016, (1.544, 56)),
    (-0.993, 0.03, None),
    (2.766, 0.771, (1.582, 30.2)),  # 15
    (1.011, 1.2, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.303, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (1.3439, -7.1406e-03, -1.2584e-03, -3.7076e-03, 2.2748e-03, -2.1163e-03, 4.9494e-04, 0.0, 0.0, 0.0),
    2: (5.5638, -2.6002e-02, -1.6753e-02, 1.0834e-02, -2.7934e-02, 1.8491e-02, -4.3349e-03, 0.0, 0.0, 0.0),
    3: (-89.152, -8.8618e-02, 1.5789e-02, -1.3578e-02, 4.176e-02, -3.364e-02, 9.0816e-03, 0.0, 0.0, 0.0),
    4: (53.616, -9.4455e-02, 1.9847e-02, -3.8965e-02, 1.7213e-01, -2.1291e-01, 9.929e-02, 0.0, 0.0, 0.0),
    6: (-82.116, -3.9e-02, -6.0053e-02, 6.3099e-02, -1.2535e-01, 1.4003e-01, -8.4345e-02, 0.0, 0.0, 0.0),
    7: (-1.0883, -1.0117e-02, -9.5912e-02, 9.9942e-02, -1.2959e-01, 9.5521e-02, -3.9248e-02, 0.0, 0.0, 0.0),
    9: (4.3325, -8.221e-02, 2.5071e-02, -7.8016e-02, 1.1147e-01, -9.8685e-02, 4.5871e-02, -8.7761e-03, 0.0, 0.0),
    10: (-17.024, -4.8432e-02, 4.225e-02, -7.0203e-02, 6.658e-02, -3.7925e-02, 1.2114e-02, -1.6959e-03, 0.0, 0.0),
    11: (-90.0, -7.1104e-02, 6.3988e-03, 2.7551e-03, -1.7544e-02, 2.0008e-02, -7.3081e-03, 8.6306e-04, 0.0, 0.0),
    12: (90.0, -5.3774e-02, 1.5142e-02, -2.3477e-02, 1.7313e-02, -9.7051e-03, 3.3712e-03, -4.3832e-04, 0.0, 0.0),
    13: (-1.5785, -1.1418e-02, 6.5824e-02, -1.3988e-01, 1.7497e-01, -1.3398e-01, 6.275e-02, -1.7346e-02, 2.5962e-03, -1.6264e-04),
    14: (-3.386, -1.2699e-01, 1.0493e-01, -9.031e-02, 5.8512e-02, -2.5769e-02, 7.5248e-03, -1.3383e-03, 1.2713e-04, -4.8426e-06),
    15: (-0.66543, -4.1341e-02, -4.7248e-04, 3.0064e-03, -1.473e-03, 4.1239e-04, -7.1759e-05, 7.5177e-06, -4.2844e-07, 1.0125e-08),
    16: (-4.636, -1.0235e-02, -5.1214e-04, 4.0181e-04, -8.6301e-05, 1.0757e-05, -8.5613e-07, 4.0947e-08, -1.0077e-09, 8.7946e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11194128B2/embodiment-5")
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
