"""Camera lens, 13 elements, 35.125 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    20: (0.0, 2.37003e-07, -3.06261e-09, 2.65152e-12, 1.65677e-14, 0.0),
    21: (0.0, 5.86403e-06, 7.29923e-10, -3.9428e-13, 2.0184e-14, 0.0),
    22: (0.0, -6.05274e-06, 1.74111e-08, -8.7853e-11, 4.1516e-13, -2.9703e-16),
    23: (0.0, -3.67037e-06, 1.99563e-08, -6.92536e-11, 2.7069e-13, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (235.294, 3.2, 1.5168),  # 1
    (31.299, 26.88, None),
    (-26.967, 3.2, 1.8467),
    (28171.365, 10.46, 1.8348),
    (-35.435, 0.3, None),  # 5
    (90.815, 7.79, 1.9229),
    (-126.369, 0.3, None),
    (201.531, 2.45, 1.8042),
    (217.108, 0.3, None),
    (39.977, 9.9, 1.5928),  # 10
    (-111.591, 2.4, 1.8467),
    (105.778, 4.99, None),
    (INF, 2.91, None),
    (47.654, 1.6, 1.8052),
    (25.495, 12.76, None),  # 15
    (37.301, 1.71, 1.7433),
    (50.867, 5.98, None),
    (-26.973, 1.3, 1.8052),
    (-77.233, 1.0, None),
    (230.304, 6.83, 1.7308),  # 20
    (-29.024, 3.44, None),
    (741.136, 4.71, 1.8074),
    (-55.339, 0.5, None),
    (-77.844, 1.6, 1.9229),
    (INF, 23.51, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10302898B2/example-5")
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
