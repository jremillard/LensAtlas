"""Wide-angle lens, 5 elements, 1.75 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.088  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.242382, -0.062039, -0.088683, 0.222032, -0.147657, 0.027293, 0.0),
    2: (0.0, 0.466606, 0.206024, 0.42404, -5.068666, 18.481333, -18.736071, 0.0),
    3: (-96.80463, -0.171925, 0.092698, -4.927126, 24.940776, -74.903367, 79.64886, 0.0),
    4: (1.8576, -0.604529, 2.469228, -9.356664, 21.688561, -28.037262, 13.103807, 0.0),
    5: (0.0, -0.886692, 2.268378, -5.237799, 8.608267, -8.04341, 3.140271, 0.0),
    6: (-1.83097, -0.381078, 0.589971, -0.393627, 0.775827, -0.519579, 0.148324, 0.0),
    7: (99.0, 0.28563, -0.58226, 0.942864, -0.942664, 0.562125, -0.143887, 0.0),
    8: (-0.77126, 0.703664, -1.409937, 2.444889, -2.584995, 1.559771, -0.380011, 0.0),
    9: (0.0, -0.73967, 0.664995, -1.13512, 1.533753, -1.356597, 0.647281, -0.125703),
    10: (-3.78121, -0.254505, 0.177839, -0.093895, 0.030426, -0.005865, 0.000596, -2.4e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.0602, 0.3492, 1.661),  # 1
    (1.593, 0.5751, None),
    (8.8363, 0.5862, 1.544),
    (-1.5141, 0.1063, None),
    (2.5048, 0.23, 1.661),  # 5
    (1.6899, 0.1106, None),
    (37.3602, 0.95, 1.544),
    (-0.7191, 0.03, None),
    (1.3112, 0.35, 1.661),
    (0.5551, 0.3577, None),  # 10
    (INF, 0.21, 1.517),
    (INF, 0.6391, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11500182B2/example-4")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
