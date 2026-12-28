"""US8305697B1/embodiment-6: miniature camera lens, 5 elements, 3.9 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.9 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.02248, 0.75, (1.535, 56.3)),  # 1
    (-23.6208, 0.1, None),
    (-9.5074, 0.26, (1.633, 23.4)),
    (36.3602, 0.044, None),
    (INF, 0.546, None),  # 5: stop
    (-4.9878, 0.494, (1.614, 25.6)),
    (24.2136, 0.178, None),
    (-4.4207, 0.96, (1.535, 56.3)),
    (-0.77383, 0.355, None),
    (-5.0052, 0.34, (1.535, 56.3)),  # 10
    (1.25577, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.454, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-8.55945, 1.3109e-01, -9.5206e-02, 1.06354e-01, -9.54904e-02, 5.26627e-02, -1.19199e-02),
    2: (1.0, -1.146e-03, 4.49655e-02, -1.13154e-01, 1.84275e-01, -1.46059e-01, 4.18989e-02),
    3: (-68.8817, -4.91241e-02, 3.6966e-02, 8.71813e-02, -2.98414e-01, 3.38514e-01, -1.41964e-01),
    4: (-0.0000000000000603961, -7.57358e-02, 9.28031e-02, -2.0973e-01, 3.88552e-01, -4.45942e-01, 2.39117e-01),
    6: (-45.1847, -2.22511e-01, -7.80825e-02, 9.95616e-02, -4.58301e-02, 3.1961e-02, 0.0),
    7: (-13.4871, -1.01306e-01, -2.79838e-02, 6.78438e-02, -3.96558e-02, 9.11921e-03, 0.0),
    8: (9.02764, -8.60242e-02, 1.53433e-01, -1.57659e-01, 1.32285e-01, -6.52787e-02, 1.38703e-02),
    9: (-2.70669, -1.56728e-01, 1.12182e-01, -6.63176e-02, 3.26801e-02, -1.00033e-02, 1.64244e-03),
    10: (-0.0226054, 9.80494e-02, -5.02408e-02, 1.01908e-02, -4.5569e-04, -9.21751e-05, 8.5953e-06),
    11: (-9.54631, -1.52943e-02, 4.3796e-03, -3.57217e-03, 9.1441e-04, -9.41347e-05, 3.30006e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8305697B1/embodiment-6")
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
