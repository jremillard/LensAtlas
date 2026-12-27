"""US11099359B2/embodiment-11: miniature camera lens, 5 elements, 3.96 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.96 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.3521, None),  # 1: stop
    (1.6761, 0.7403, (1.546, 54.11)),
    (10.3438, 0.0783, None),
    (-67.5276, 0.217, (1.666, 20.37)),
    (8.6979, 0.3049, None),  # 5
    (INF, 0.4637, (1.666, 20.37)),
    (INF, 0.3553, None),
    (-3.6975, 0.5883, (1.546, 54.11)),
    (-1.4695, 0.0492, None),
    (-129.8147, 0.4048, (1.666, 20.37)),  # 10
    (70.273, 0.2034, None),
    (3.3812, 0.4112, (1.546, 54.11)),
    (1.1854, 0.5392, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.4244, None),  # 15
    (INF, -0.003666, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.7364, 1.1351e-02, 6.6283e-02, -2.9185e-01, 7.7746e-01, -1.2558e+00, 1.1823e+00, -6.0362e-01, 1.2725e-01, 0.0),
    3: (-0.6, -9.4745e-02, 9.3457e-02, -9.4163e-02, 2.4375e-01, -7.8943e-01, 1.2254e+00, -8.8754e-01, 2.4464e-01, 0.0),
    4: (-0.6, -1.1088e-01, 1.8004e-01, 1.946e-01, -9.4224e-01, 1.3882e+00, -9.2649e-01, 2.4016e-01, 0.0, 0.0),
    5: (-27.2506, -6.1347e-02, 1.1321e-01, 4.9645e-01, -2.3523e+00, 5.0463e+00, -6.0076e+00, 3.8655e+00, -1.0443e+00, 0.0),
    6: (21.8544, -1.7943e-01, 3.4005e-01, -1.6817e+00, 4.3596e+00, -6.3259e+00, 4.769e+00, -1.4528e+00, 0.0, 0.0),
    7: (-14.7928, -1.0757e-01, 8.6201e-02, -2.2178e-01, 2.7751e-01, -1.5867e-01, 1.6119e-02, 2.4392e-02, -8.0788e-03, 0.0),
    8: (1.8809, -6.1868e-02, 1.0178e-01, 1.2546e-01, -7.8959e-01, 1.2495e+00, -9.5491e-01, 3.6731e-01, -5.7427e-02, 0.0),
    9: (-0.9305, 2.9596e-02, -3.3213e-03, -8.3363e-02, 1.1221e-01, -7.4473e-02, 3.4011e-02, -9.4328e-03, 1.0922e-03, 0.0),
    10: (-6.0, 1.9439e-01, -3.2815e-01, 1.5571e-01, 3.2965e-03, -4.1513e-02, 2.103e-02, -5.7214e-03, 1.1139e-03, -1.1794e-04),
    11: (-6.0, 3.1827e-01, -5.3518e-01, 4.281e-01, -2.1973e-01, 7.5401e-02, -1.7108e-02, 2.4491e-03, -1.9861e-04, 6.871e-06),
    12: (-1.2295, -1.4095e-01, -7.4006e-02, 1.068e-01, -4.9206e-02, 1.2434e-02, -1.8943e-03, 1.736e-04, -8.8169e-06, 1.9029e-07),
    13: (-5.2961, -1.3021e-01, 4.211e-02, -4.4879e-03, -1.5881e-03, 7.185e-04, -1.29e-04, 1.2009e-05, -5.3839e-07, 8.0442e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 8, 4: 10, 5: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11099359B2/embodiment-11")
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
