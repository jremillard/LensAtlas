"""US11719913B2/example-3: miniature camera lens, 7 elements, 5.42 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.42 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.5605, 0.3462, (1.546, 56.11)),  # 1
    (2.5657, 0.0463, None),
    (2.5302, 0.8671, (1.546, 56.11)),
    (24.06, 0.0729, None),
    (INF, -0.05, None),  # 5: stop
    (4.0022, 0.25, (1.678, 19.25)),
    (2.6421, 0.5509, None),
    (76.2566, 0.5303, (1.546, 56.11)),
    (-73.7338, 0.2614, None),
    (10.1921, 0.4384, (1.666, 20.4)),  # 10
    (6.3583, 0.4026, None),
    (6.0998, 0.9353, (1.546, 56.11)),
    (-2.5313, 0.5333, None),
    (-3.7497, 0.4, (1.536, 55.74)),
    (2.8231, 0.1911, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.8241, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.1565, -5.1e-03, -5.3325e-03, 1.749e-05, 6.8385e-03, -7.5997e-03, 3.9168e-03, -1.047e-03, 1.3833e-04, -7.1012e-06),
    2: (-0.7062, -2.6849e-03, -5.5754e-02, 6.4365e-02, -4.0152e-02, 1.563e-02, -3.7504e-03, 6.8515e-04, -1.1966e-04, 1.1507e-05),
    3: (-0.4006, 2.8186e-03, -3.4776e-02, 2.4059e-02, 5.4144e-03, -1.8704e-02, 1.3236e-02, -4.6239e-03, 8.2039e-04, -5.923e-05),
    4: (-23.8329, -3.7161e-02, 9.0409e-02, -1.3848e-01, 1.3319e-01, -8.4798e-02, 3.5701e-02, -9.5254e-03, 1.455e-03, -9.672e-05),
    6: (3.8518, -8.5109e-02, 1.0161e-01, -1.2811e-01, 1.1823e-01, -7.4015e-02, 3.0901e-02, -8.231e-03, 1.2572e-03, -8.3977e-05),
    7: (0.5788, -4.9194e-02, 1.432e-02, 3.2075e-02, -7.3267e-02, 8.103e-02, -5.2173e-02, 1.9714e-02, -4.015e-03, 3.3515e-04),
    8: (99.0, -2.5094e-02, 2.3978e-02, -5.9432e-02, 6.9633e-02, -5.0041e-02, 1.9166e-02, -2.282e-03, -7.1124e-04, 1.8616e-04),
    9: (-99.0, -5.5119e-02, 2.6286e-02, 9.2461e-03, -6.8999e-02, 8.7163e-02, -5.9192e-02, 2.3506e-02, -5.108e-03, 4.6783e-04),
    10: (15.9741, -1.2617e-01, 1.0238e-01, -1.0554e-01, 9.288e-02, -6.2475e-02, 2.7286e-02, -6.8705e-03, 8.7511e-04, -4.1549e-05),
    11: (-38.8197, -1.0796e-01, 7.9153e-02, -7.4249e-02, 5.9516e-02, -3.3959e-02, 1.2501e-02, -2.756e-03, 3.2873e-04, -1.6282e-05),
    12: (-24.1327, -2.5315e-02, 7.4687e-03, -1.2912e-02, 1.0437e-02, -4.6246e-03, 1.1946e-03, -1.8245e-04, 1.5508e-05, -5.6888e-07),
    13: (-17.3874, -7.3147e-02, 6.3236e-02, -4.6339e-02, 2.1878e-02, -6.3888e-03, 1.1561e-03, -1.2622e-04, 7.6132e-06, -1.9476e-07),
    14: (-1.0205, -7.099e-02, 2.224e-02, -4.9091e-03, 1.2885e-03, -2.5404e-04, 3.0398e-05, -2.1194e-06, 7.9987e-08, -1.2693e-09),
    15: (-15.706, -4.2995e-02, 1.3783e-02, -3.0991e-03, 4.6247e-04, -4.5989e-05, 2.9619e-06, -1.1855e-07, 2.7687e-09, -3.0758e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11719913B2/example-3")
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
