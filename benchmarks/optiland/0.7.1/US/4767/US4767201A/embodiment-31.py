"""Camera lens, 5 elements, 100 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    4: (1.21956, -0.004026, 0.0, 2.63085e-06, 1.37595e-07, 7.28474e-10, -8.86419e-11, -1.42475e-12, -3.03952e-14, -3.3665e-16),
    9: (-0.0303103, -0.00848312, 0.0, 2.21494e-06, 1.2547e-07, -5.97302e-09, -2.14538e-10, -4.67757e-12, -8.47523e-14, -1.38487e-15),
    10: (-1.31433, 0.00381387, 0.0, -6.17439e-06, -1.06032e-07, -2.77079e-09, -2.45322e-11, -8.06784e-12, 7.48805e-14, 1.04863e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (24.38, 8.12, 1.60311),  # 1
    (34.791, 3.33, None),
    (-64.815, 2.0, 1.84666),
    (49.204, 0.67, None),
    (52.157, 2.27, 1.492),  # 5
    (66.69, 0.33, None),
    (43.398, 6.96, 1.63636),
    (-45.921, 25.98, None),
    (-16.915, 2.67, 1.492),
    (-17.658, 43.2, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4767201A/embodiment-31")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^1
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
