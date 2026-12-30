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
    5: (-1.04606, -0.00371564, 0.0, -8.24299e-06, 0.0, -5.76765e-09, 0.0, -1.10664e-12, 0.0, -1.69979e-16),
    9: (-0.0303103, -0.00848593, 0.0, 2.21714e-06, 1.25637e-07, -5.98291e-09, -2.14965e-10, -4.68841e-12, -8.49769e-14, -1.389e-15),
    10: (-1.31433, 0.00381513, 0.0, -6.18052e-06, -1.06172e-07, -2.77537e-09, -2.4581e-11, -8.08655e-12, 7.5079e-14, 1.05176e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (24.255, 7.68, 1.60311),  # 1
    (41.928, 3.33, None),
    (-67.703, 2.0, 1.84666),
    (63.787, 0.67, None),
    (57.957, 2.4, 1.492),  # 5
    (126.241, 0.33, None),
    (43.362, 6.46, 1.63636),
    (-44.918, 25.61, None),
    (-16.909, 2.67, 1.492),
    (-17.652, 43.74, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4767201A/embodiment-32")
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
