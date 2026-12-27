"""US8724238B2/embodiment-5: miniature camera lens, 5 elements, 3.13 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.13 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.17, None),  # 1: stop
    (1.203, 0.395, (1.569, 71.3)),
    (3.74, 0.263, None),
    (-100.0, 0.24, (1.607, 26.6)),
    (3.76, 0.1, None),  # 5
    (-2.104, 0.377, (1.535, 56.3)),
    (-0.792, 0.242, None),
    (-0.703, 0.26, (1.607, 26.6)),
    (-0.817, 0.558, None),
    (-1.461, 0.24, (1.535, 56.3)),  # 10
    (-39.37, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.401, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.32607, -1.8375e-02, 2.546e-02, -1.9242e-01, 5.6216e-01, -8.711e-01, -1.1014e+00, 0.0),
    3: (-21.375, -2.9167e-02, -2.9084e-01, 5.1796e-01, -1.535e+00, -2.4386e-01, -1.1547e+00, 0.0),
    4: (-1.0, -6.7811e-01, 2.509e-01, -2.1701e+00, 2.8311e+00, -1.008e+00, -1.358e+00, 0.0),
    5: (0.0, -3.9572e-01, 1.1093e-01, -1.2763e-01, 2.0315e-01, -1.7787e-01, -1.0607e-01, 0.0),
    6: (-8.8005, -4.7257e-02, 4.2659e-01, 3.9344e-01, -5.1842e-01, -1.404e+00, 2.9225e+00, -1.9482e+00),
    7: (-0.40489, 4.571e-01, 3.1558e-02, 3.6293e-01, 3.8193e-01, -5.2963e-01, 3.0662e-01, 1.539e-01),
    8: (-1.8455, 4.2589e-01, -3.4861e-01, 3.1795e-01, -7.3914e-01, 7.7931e-01, -4.2524e-01, -4.9214e-01),
    9: (-1.1259, 3.2238e-01, -1.3467e-01, 1.7744e-01, 2.2741e-02, -1.9066e-01, -1.2328e-01, 1.4494e-01),
    10: (-6.2483, -1.302e-01, 1.0374e-01, -1.3507e-01, 9.2831e-02, 4.5826e-03, -3.0896e-02, 9.149e-03),
    11: (-1.0, -4.5604e-02, -1.9916e-02, -4.3357e-03, 7.6969e-03, -1.9565e-03, -5.5904e-04, 1.8818e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8724238B2/embodiment-5")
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
