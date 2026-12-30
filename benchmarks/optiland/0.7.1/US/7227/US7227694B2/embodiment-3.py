"""Camera lens, 7 elements, 23.941 mm, f/1.99. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13
    7: (-0.6884053, -0.00033806857, -0.00039731559, -0.00010724916, -1.6687845e-06, 1.2128268e-06, -1.0474674e-08, 5.2279487e-10, 6.1372419e-11, 3.3590719e-12, 3.168141e-14, 2.9565867e-16),
    8: (-0.8276646, -0.00041842453, -7.4527082e-05, -0.00012628946, 3.7720924e-07, 1.873455e-06, 2.1172242e-08, -2.9923476e-09, -1.8076624e-10, 2.3418557e-12, 2.7475526e-14, 2.2198238e-16),
    11: (0.0572428, 0.00050877706, -3.8970387e-06, 8.9428854e-06, 2.0407906e-07, -1.9488064e-07, -4.2895437e-09, 7.5434999e-10, 1.3083557e-10, 2.0605802e-12, 8.3937672e-15, -5.5629501e-16),
    12: (-0.0672766, 0.00064314635, 2.162092e-05, 3.622644e-06, -3.9753407e-08, -8.1436235e-08, -1.6212998e-09, -9.8415989e-10, 9.4126126e-11, 4.1782545e-12, 1.203134e-13, 3.0664456e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-29.5448, 0.71, 1.64769),  # 1
    (9.202, 3.259, 1.883),
    (25.7472, 0.1, None),
    (12.6172, 2.933, 1.804),
    (130.8193, 1.421, None),  # 5
    (INF, 0.575, None),
    (13.288, 1.0, 1.68893),
    (10.9101, 2.159, None),
    (80.308, 5.915, 1.72916),
    (-11.3907, 0.1, None),  # 10
    (-17.2229, 1.579, 1.49023),
    (-26.7866, 3.227, None),
    (-10.9064, 1.0, 1.58144),
    (44800600.7662, 10.10515, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7227694B2/embodiment-3")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
