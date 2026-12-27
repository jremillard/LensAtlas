"""US9366845B2/embodiment-13: miniature camera lens, 7 elements, 5.18 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.18 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.385, 1.008, (1.544, 55.9)),  # 1
    (21.064, 0.035, None),
    (INF, 0.035, None),  # 3: stop
    (3.958, 0.24, (1.64, 23.3)),
    (2.171, 0.298, None),  # 5
    (4.3, 0.375, (1.535, 56.3)),
    (4.929, 0.24, None),
    (6.704, 0.513, (1.544, 55.9)),
    (-27.268, 0.384, None),
    (-2.515, 0.483, (1.535, 56.3)),  # 10
    (-2.311, 0.05, None),
    (4.013, 0.63, (1.535, 56.3)),
    (3.431, 0.521, None),
    (3.965, 0.641, (1.544, 55.9)),
    (2.027, 0.55, None),  # 15
    (INF, 0.35, (1.517, 64.2)),
    (INF, 0.176, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.12342, 6.2894e-04, -3.9444e-03, 4.8939e-03, -3.9053e-03, 1.5291e-03, -2.5994e-04, 0.0),
    2: (-54.024, -5.1866e-02, 7.0917e-02, -5.6186e-02, 2.3824e-02, -4.1985e-03, -9.757e-05, 0.0),
    4: (-30.797, -7.1581e-02, 8.1607e-02, -5.5232e-02, 2.2933e-02, -4.5695e-03, 4.5844e-05, 0.0),
    5: (-12.3, 4.9076e-02, -4.6676e-02, 5.4443e-02, -3.2824e-02, 1.0694e-02, -1.4476e-03, 0.0),
    6: (-3.4382, -2.9698e-03, -4.3978e-03, 3.1752e-03, -2.4545e-03, 1.0537e-03, -1.7663e-04, 0.0),
    7: (-18.245, -6.9906e-03, -3.8719e-03, -8.7173e-04, -4.3155e-04, 2.5571e-05, 0.0, 0.0),
    8: (-65.557, -1.3965e-02, -8.5228e-03, -1.7376e-03, 3.7579e-04, 5.6777e-05, 0.0, 0.0),
    9: (-90.0, -5.3443e-02, 2.3836e-02, -1.1745e-02, -7.1121e-03, 9.5507e-03, -3.433e-03, 4.0471e-04),
    10: (0.81992, -1.4757e-02, 5.5912e-02, -4.6287e-02, 2.3409e-02, -5.3994e-03, 4.037e-04, 0.0),
    11: (-7.241, -7.0388e-02, 5.5116e-02, -3.3072e-02, 1.2857e-02, -2.5287e-03, 1.9293e-04, 0.0),
    12: (-17.387, -1.2261e-02, 6.1487e-03, -9.1594e-03, 3.0021e-03, -5.6901e-04, 5.0007e-05, 0.0),
    13: (-26.104, -5.6535e-03, 2.6134e-03, -2.9614e-03, 6.6053e-04, -5.3525e-05, 1.3385e-06, 0.0),
    14: (-1.3857, -1.4626e-01, 3.9603e-02, -6.4509e-03, 7.956e-04, -7.121e-05, 3.8565e-06, -9.2763e-08),
    15: (-1.5538, -1.1057e-01, 3.456e-02, -8.2963e-03, 1.3376e-03, -1.3096e-04, 6.9293e-06, -1.5085e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9366845B2/embodiment-13")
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
