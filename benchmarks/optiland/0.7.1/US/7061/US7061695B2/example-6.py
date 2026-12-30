"""Camera lens, 3 elements, 5 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.1488323, 0.0, 0.0, 0.0, 0.0),
    2: (5.720166, 0.07911972, -0.3086844, 0.8912385, -0.68632905),
    5: (0.0, 0.009450507, 8.5824134e-05, 0.00068959484, 0.00054915085),
    6: (-5.744951, 0.0010169544, -0.00029482389, 7.074586e-05, -2.3252482e-05),
    7: (0.0, 0.004427226, -0.0021136467, 0.00021423077, -2.4599791e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.372571, 1.1998, 1.53),  # 1
    (2.521081, 0.2651, None),
    (INF, 0.6574, None),
    (-1.180721, 0.8072, 1.59),
    (-1.900876, 0.0979, None),  # 5
    (4.776188, 1.5097, 1.53),
    (-100.073, 0.9695, None),
    (INF, 0.406, 1.517),
    (INF, 0.025, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7061695B2/example-6")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
