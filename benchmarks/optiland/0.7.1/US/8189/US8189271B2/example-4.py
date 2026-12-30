"""Wide-angle lens, 4 elements, 0.747 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 7
EPD = 0.037  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, 0.331724, -0.0984286, 0.00854765, -0.000506418, -0.00297624, 0.00143933, 0.000111682, -4.54896e-05, -1.22659e-05, -2.9601e-06, -1.40888e-06, 8.92306e-07, -4.38388e-08, 3.33128e-08, 2.98323e-09, -4.32091e-09, -6.20983e-10, 2.33047e-10),
    4: (-1.0, 0.723641, -0.51561, 0.375495, 0.290164, -0.187131, -0.23626, -0.0340217, 0.0802791, 0.0561206, -0.0145366, 0.010673, -0.0089784, -0.00479673, -0.00175237, 0.000818736, 0.000711272, 0.000668789, -0.000358305),
    5: (-1.0, 0.329948, -0.323722, 0.321426, 0.0365941, -0.355934, 0.304225, -0.103584, 0.030654, -0.0260844, 0.00317014, -0.00484801, 0.00489392, 0.00289659, 0.0020405, -0.00253706, 0.000118633, -0.000580459, 0.000361968),
    6: (-1.0, 0.0179324, 0.163099, -0.311678, 0.0800877, 0.461247, -0.405123, -0.0528966, -0.314003, 0.364803, 0.547454, -0.33942, -0.172187, -0.0431754, -0.0881009, -0.169928, 0.374183, 0.0673019, -0.132883),
    8: (-1.0, 0.130391, -1.42754, 2.70107, 17.27, -116.005, 256.208, -244.764, 337.553, 25.6704, -5116.4, 12072.5, -5032.5, -933.913, -25898.6, 28304.9, 40399.6, -75027.2, 31047.4),
    9: (-1.0, 0.10763, -0.88765, 2.86916, -4.12754, 1.64737, 0.927964, 1.26283, -1.23575, -4.7893, 5.97614, -1.28573, -0.0496596, -0.704167, -0.0142738, 0.351491, -0.0575321, 0.00263638, -0.0137522),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (14.1341, 1.1, 1.7762),  # 1
    (4.1108, 2.5578, None),
    (-1.3549, 1.1, 1.5334),
    (482.1259, 0.4439, None),
    (2.9911, 2.0417, 1.61965),  # 5
    (-8.5307, 0.6429, None),
    (INF, 0.05, None),
    (48.1089, 1.6665, 1.5334),
    (-0.9264, 1.767651, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8189271B2/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
