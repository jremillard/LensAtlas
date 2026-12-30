"""Camera lens, 7 elements, 33.08 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (-2.6885, -0.000104742, 5.62415e-07, -4.65789e-08, 2.52007e-09, -5.22231e-11, 3.79457e-13),
    5: (0.0, -0.000481826, -2.05447e-06, -4.94086e-08, 1.93962e-09, -6.95594e-11, 0.0),
    9: (0.0, -0.00045534, -4.28696e-06, 3.05739e-08, -4.04397e-09, 3.30442e-11, 0.0),
    10: (0.0, -0.000430569, 3.47076e-06, -7.9364e-08, 1.63383e-09, -1.90372e-11, 7.68428e-14),
    11: (0.0, 0.000525524, -7.46425e-06, 3.18527e-07, -4.06261e-09, 1.74226e-11, 2.64968e-14),
    12: (-0.776547, 0.000131469, 1.25454e-06, -2.88332e-08, 7.18099e-10, -5.93048e-12, 1.52782e-14),
    13: (0.0, -0.000576433, 8.17828e-06, -1.15678e-07, 9.44995e-10, -4.20503e-12, 5.71111e-15),
    14: (0.0, -0.00064462, 9.84059e-06, -1.34057e-07, 1.11603e-09, -5.29814e-12, 9.97952e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (14.12, 1.5, 1.72825),  # 1
    (12.036, 4.92, 1.804),
    (39.963, 1.12, None),
    (11.035, 1.33, 1.6804),
    (7.194, 3.74, None),  # 5
    (INF, 3.55, None),
    (-22.824, 1.45, 1.804),
    (-18.868, 0.84, None),
    (-23.27, 3.35, 1.6804),
    (-47.108, 1.0, None),  # 10
    (-9.509, 3.17, 1.5311),
    (-8.011, 0.2, None),
    (11.951, 2.92, 1.6155),
    (12.696, 11.887229, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12535650B2/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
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
