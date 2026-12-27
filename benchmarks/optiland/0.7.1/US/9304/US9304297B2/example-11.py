"""US9304297B2/example-11: miniature camera lens, 6 elements, 2.89 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.89 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.31571, 0.527, (1.53385, 53.84)),  # 1
    (-3.79925, 0.09, None),
    (INF, 0.0, None),  # 3: stop
    (2.48145, 0.926, (1.53385, 53.84)),
    (-0.98326, 0.07, None),  # 5
    (-1.40368, 0.3, (1.63351, 23.63)),
    (-8.75319, 0.859, None),
    (-0.84607, 0.577, (1.53385, 53.84)),
    (-0.86195, 0.07, None),
    (43.07915, 0.34, (1.63351, 23.63)),  # 10
    (11.00956, 0.15, None),
    (2.04705, 0.474, (1.53385, 53.84)),
    (1.92523, 0.4, None),
    (INF, 0.145, (1.51633, 64.14)),
    (INF, 0.515, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    1: (-0.61726627, 4.6584497e-03, 3.7767486e-04, -2.7342331e-03, -4.9418422e-03, -5.7620255e-03, 2.0265394e-03, 2.842096e-02, -1.0324513e-02),
    2: (-1.58883556, -1.7563496e-04, -1.2637067e-05, -2.5714514e-05, -1.7980538e-02, -9.505661e-02, 2.9583359e-02, 2.4526859e-01, -1.7899506e-02),
    4: (-23.869515, 2.0391271e-03, 2.6285521e-01, -5.1054859e-01, 4.3407034e-01, -1.2400145e-01, -4.7307691e-01, 6.3121385e-01, -3.5107072e-01),
    5: (-0.21924989, 2.3658275e-01, -3.1523254e-02, 1.2330183e-01, -2.2857097e-01, -1.066491e-01, 5.2958531e-02, -1.1720575e-01, 2.7395102e-01),
    6: (-4.0363826, 2.0762168e-01, -2.1605583e-01, 8.6865879e-02, -3.2496708e-01, -1.4333517e-01, 2.5883482e-01, -2.5684075e-02, 1.0992968e-01),
    7: (-7.0051831, 3.4723023e-02, -8.5152412e-02, 4.3005558e-01, -9.948884e-01, 8.6635508e-01, -2.4456346e-01, -2.6212124e-02, 5.9939986e-03),
    8: (-0.79302926, -2.58253e-01, 1.1424705e+00, -3.1255552e+00, 5.097227e+00, -4.2057663e+00, 1.2419463e+00, 4.5790454e-01, -2.8880724e-01),
    9: (-0.969194117, -2.3870152e-01, 7.8526394e-01, -1.7730761e+00, 1.9865915e+00, -9.7865302e-01, -6.9916549e-02, 2.7027304e-01, -6.3458542e-02),
    10: (-0.54868962, -4.0970756e-05, -4.7693191e-02, -8.2209806e-03, -7.9065709e-04, 6.2794215e-04, 5.549791e-04, 2.7464894e-05, -7.9753015e-04),
    11: (-2.000009, -8.9185908e-02, 2.6118674e-02, -2.7140366e-03, -2.4187394e-03, -1.0817768e-03, -3.8923527e-04, 1.5380973e-05, 2.2023605e-04),
    12: (-4.3209658, 8.1468624e-02, -5.3645148e-01, 4.7514598e-01, -1.3909847e-01, -4.0990568e-02, 4.2392858e-02, -1.133816e-02, 1.0205333e-03),
    13: (-8.1857281, 8.6517754e-02, -2.3689236e-01, 1.2076764e-01, 3.0210676e-02, -6.027684e-02, 2.7522078e-02, -5.6210969e-03, 4.2538038e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9304297B2/example-11")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
