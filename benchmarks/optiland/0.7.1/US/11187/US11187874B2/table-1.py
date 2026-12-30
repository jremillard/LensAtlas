"""Camera lens, 9 elements, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.058  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    5: (-9.35, -0.00177, -0.000138, -1.23e-06, 2.82e-06, -1.58e-07, 0.0, 0.0),
    6: (-0.75, -0.000694, 0.00021, -4.81e-05, -3.26e-06, 4.96e-06, 0.0, 0.0),
    11: (1.28, -0.00151, -0.00025, 0.000295, 1.58e-05, -2.3e-06, 0.0, 0.0),
    12: (-2.44, 0.00747, -0.000788, 0.000767, -1.39e-05, -7.49e-07, 0.0, 0.0),
    16: (-0.24, 0.0016, -5.83e-05, -4.59e-05, -2.54e-06, 1.54e-06, -8.29e-07, 8.6e-08),
    17: (4.86, 0.00997, -0.000563, 1.1e-05, 4.2e-06, -7.21e-06, 7.84e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.3, 2.2, 1.8),  # 1
    (6.88, 3.07, None),
    (8.75, 0.95, 1.8),
    (3.79, 2.0, None),
    (6.47, 0.5, 1.75),  # 5
    (1.836, 1.68, None),
    (-51.09, 0.5, 1.8),
    (10.1, 4.4, 1.85),
    (-7.02, 1.73, None),
    (INF, -0.2, None),  # 10
    (3.72, 1.21, 1.61),
    (-5.31, 0.41, None),
    (-16.36, 0.5, 1.85),
    (2.47, 1.79, 1.6),
    (INF, 1.57, None),  # 15
    (5.67, 1.4, 1.61),
    (-8.72, 0.5, None),
    (INF, 0.7, 1.52),
    (INF, 0.591, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11187874B2/table-1")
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
