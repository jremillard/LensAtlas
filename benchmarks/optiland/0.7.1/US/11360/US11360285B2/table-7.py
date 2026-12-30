"""Miniature camera lens, 6 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.058  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.022057, -0.00332, 0.000293, -1.2e-05),
    4: (0.0, 0.021159, 0.007749, -0.00158, 0.000498),
    5: (0.0, -0.023916, 0.004073, -0.002305, 0.000397),
    6: (0.0, -0.001319, 0.000823, 0.0, 0.0),
    10: (0.0, -0.005284, -0.01539, 0.002147, -0.00012),
    11: (0.0, -0.023519, 0.005969, -0.001652, 8.6e-05),
    12: (0.0, -0.062308, 0.016333, -0.002216, 0.0),
    13: (0.0, -0.017908, -0.000703, 0.000752, -6.3e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.605, 0.853, 1.7725),  # 1
    (2.874, 1.661, None),
    (-16.267, 0.424, 1.5348),
    (1.914, 1.271, None),
    (-8.071, 2.2, 1.6142),  # 5
    (-2.897, 1.1, None),
    (INF, 0.458, None),
    (3.808, 1.31, 1.5286),
    (-2.686, 0.202, None),
    (-5.319, 0.4, 1.6612),  # 10
    (3.092, 0.158, None),
    (2.786, 1.363, 1.5348),
    (-3.492, 0.1, None),
    (INF, 0.4, 1.5168),
    (INF, 2.102, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11360285B2/table-7")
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
out["bf"] = focus(lens)
out["f"] = focal_length(lens)
print(json.dumps(out))
