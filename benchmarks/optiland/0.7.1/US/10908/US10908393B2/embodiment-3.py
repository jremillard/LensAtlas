"""US10908393B2/embodiment-3: wide-angle lens, 7 elements, 2.44 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.44 / 1.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (-5.42, 0.3, (1.618, 47.8)),  # 1
    (2.001, 0.527, None),
    (2.827, 0.601, (1.55, 51)),
    (-2.815, 0.242, None),
    (INF, -0.192, None),  # 5: stop
    (3.288, 0.882, (1.544, 56)),
    (-2.804, 0.165, None),
    (-195.261, 0.2, (1.671, 19.5)),
    (2.328, 0.081, None),
    (1.504, 0.256, (1.544, 56)),  # 10
    (1.753, 0.593, None),
    (-5.292, 0.465, (1.544, 56)),
    (-1.09, 0.129, None),
    (1.682, 0.3, (1.586, 32.6)),
    (0.75, 0.5, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.441, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (1.6033, 1.6159e-01, -2.2159e-01, 2.1834e-01, -1.6752e-01, 1.021e-01, -4.7255e-02, 1.5037e-02, -2.8305e-03, 2.3258e-04),
    2: (1.7932, 2.2485e-01, -2.8084e-01, 2.9944e-01, -3.9361e-01, 5.7495e-01, -5.8124e-01, 3.4015e-01, -1.3415e-01, 4.0058e-02),
    3: (-3.7535, -3.4225e-02, -5.4552e-02, -1.1318e-01, 2.8565e-01, -2.943e-01, 7.8978e-02, 9.7873e-02, -7.887e-02, 2.2326e-02),
    4: (-9.1121, -1.3263e-01, 2.7694e-01, -1.2598e+00, 3.9676e+00, -7.9093e+00, 9.8025e+00, -7.3063e+00, 2.994e+00, -5.1414e-01),
    6: (-15.691, 5.7773e-02, 8.5202e-02, -3.956e-03, -1.0121e-01, 1.2516e-01, 6.2228e-02, -1.5137e-02, -2.5092e-01, 1.7671e-01),
    7: (3.2533, -2.941e-02, -4.298e-02, 2.4404e-01, -1.7086e-01, -1.5304e-01, 3.1375e-01, 1.2962e-01, -5.3282e-01, 3.0617e-01),
    8: (-86.146, 7.5533e-02, -5.5001e-01, 7.2858e-01, -2.9775e-01, -2.7654e-01, -9.5771e-02, 2.1009e-01, 4.153e-01, -4.2297e-01),
    9: (1.5577, -5.601e-02, 2.2246e-01, -9.0211e-01, 1.4651e+00, -3.8857e-01, -2.1356e+00, 3.2013e+00, -1.8636e+00, 4.0007e-01),
    10: (-13.459, -1.0426e-01, 1.5596e-01, -1.9473e-01, 5.01e-01, -1.3659e+00, 2.2265e+00, -2.0451e+00, 1.0069e+00, -2.1054e-01),
    11: (-21.903, 1.1893e-01, -9.8028e-01, 3.3347e+00, -7.4684e+00, 1.1254e+01, -1.1223e+01, 7.0564e+00, -2.5203e+00, 3.8878e-01),
    12: (-90.0, 6.9282e-02, -6.7644e-02, 4.499e-01, -1.6654e+00, 2.8153e+00, -2.61e+00, 1.3776e+00, -3.9049e-01, 4.6267e-02),
    13: (-4.3489, 1.0468e-01, 4.2365e-01, -1.2915e+00, 1.6339e+00, -1.1693e+00, 5.0436e-01, -1.3053e-01, 1.8813e-02, -1.1717e-03),
    14: (-46.587, 1.8296e-01, -2.9871e-01, 1.9126e-01, -6.6507e-02, 1.3173e-02, -1.3639e-03, 4.2788e-05, 3.8006e-06, -2.6491e-07),
    15: (-6.3353, 2.8597e-02, -1.008e-01, 8.0033e-02, -3.9102e-02, 1.276e-02, -2.7411e-03, 3.6667e-04, -2.7389e-05, 8.665e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10908393B2/embodiment-3")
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
