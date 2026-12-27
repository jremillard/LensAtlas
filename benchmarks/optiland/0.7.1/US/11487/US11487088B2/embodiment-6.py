"""US11487088B2/embodiment-6: wide-angle lens, 7 elements, 4.88 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.88 / 1.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.2706, 0.601, (1.545, 56.1)),  # 1
    (7.0996, 0.109, None),
    (INF, 0.251, None),  # 3: stop
    (24.8155, 0.605, (1.545, 56.1)),
    (-5.0547, -0.238, None),  # 5
    (INF, 0.263, None),
    (9.0319, 0.28, (1.669, 19.5)),
    (4.1454, 0.447, None),
    (4.7749, 0.315, (1.639, 23.5)),
    (4.7743, 0.364, None),  # 10
    (-4.8708, 0.554, (1.566, 37.4)),
    (17.9477, 0.087, None),
    (2.944, 1.056, (1.544, 56)),
    (-1.7123, 0.28, None),
    (-46.2421, 0.606, (1.534, 55.9)),  # 15
    (1.3222, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.269, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    1: (0.0, -8.01612643e-03, -3.19979219e-03, -5.51502769e-05, 4.15525846e-04, -5.25808245e-04, 1.7148791e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, -1.07186586e-02, -3.37548144e-02, 7.17235143e-02, -9.21422308e-02, 6.85915898e-02, -2.70400148e-02, 4.50868053e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-73.1623, -2.71609618e-02, -1.76942831e-02, 2.50667894e-02, -2.79872999e-02, 2.10475378e-02, -9.06135162e-03, 1.69815423e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (2.25553, -2.10445117e-03, -1.16043806e-01, 1.75127088e-01, -1.51684917e-01, 7.70397246e-02, -2.16891128e-02, 2.61091786e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 1.18912865e-02, -9.35926542e-02, 1.12952301e-01, -8.1857467e-02, 3.35112519e-02, -7.38590673e-03, 7.02877379e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -5.09230792e-03, -1.47064575e-02, 7.71992771e-03, -1.82657964e-03, -8.17087476e-04, 5.08592874e-04, -7.67731465e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-51.815, 1.09237038e-02, -6.4403484e-02, 2.5796327e-02, 3.71209216e-02, -6.49994944e-02, 4.4753939e-02, -1.61661571e-02, 2.99290624e-03, -2.23375308e-04, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 9.23565995e-05, -7.49114461e-02, 7.37393478e-02, -4.08433802e-02, 1.17379168e-02, -1.03390554e-03, -3.39778413e-04, 9.55221814e-05, -6.48940236e-06, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 7.71132502e-02, -1.22402961e-01, 1.17477504e-01, -7.19891901e-02, 3.13968365e-02, -9.98695074e-03, 2.13273467e-03, -2.62223542e-04, 1.37048047e-05, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 6.23636144e-03, -1.30001568e-01, 9.82886942e-02, -4.13946109e-02, 1.13314911e-02, -1.97938959e-03, 2.10996616e-04, -1.27482654e-05, 3.49436914e-07, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 4.25969539e-03, -4.01329465e-02, 3.6838856e-02, -2.82780496e-02, 1.73544061e-02, -8.15184736e-03, 2.8031141e-03, -6.89483773e-04, 1.19292637e-04, -1.41416778e-05, 1.09193012e-06, -4.94197221e-08, 9.93828428e-10),
    14: (-9.81662, -3.06888025e-02, 1.27098005e-01, -9.82523302e-02, 4.4244765e-02, -1.38711902e-02, 3.1751859e-03, -5.35671765e-04, 6.62069319e-05, -5.89524224e-06, 3.6679291e-07, -1.50935505e-08, 3.68404129e-10, -4.03300311e-12),
    15: (0.0, -1.16055568e-02, -2.03386377e-02, 1.38331685e-02, -4.74266245e-03, 1.14198832e-03, -2.10053492e-04, 2.94191559e-05, -3.04614324e-06, 2.25966017e-07, -1.15877499e-08, 3.88804494e-10, -7.6695115e-12, 6.74060818e-14),
    16: (-4.4242, -4.10493019e-02, 1.3500657e-02, -3.84959577e-03, 9.29882548e-04, -1.85703929e-04, 2.91984382e-05, -3.45487301e-06, 2.98224638e-07, -1.83150833e-08, 7.75278755e-10, -2.14349166e-11, 3.47703983e-13, -2.50599855e-15),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11487088B2/embodiment-6")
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
