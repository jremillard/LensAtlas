"""Miniature camera lens, 4 elements, 4.73 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.75705, -0.013807, -0.0047449, -0.0058954, 0.0, 0.0),
    2: (-0.32773, 0.021174, -0.018348, -0.00092797, 0.0, 0.0),
    3: (-9.2297, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (1.7265, -0.048532, 0.024816, -0.0084062, 0.0, 0.0),
    5: (-3.7962, -0.036315, 0.017952, -0.0016723, 0.0, 0.0),
    6: (-3.2952, -0.055633, 0.022733, -0.0039444, 0.00070793, 8.5142e-06),
    7: (-0.85943, 0.16489, -0.021445, -0.00055743, 0.0010533, -0.00016912),
    8: (-6.5293, 0.023376, -0.0023842, -0.0010895, 0.00021293, -1.3396e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.957, 1.05, 1.5318),  # 1
    (-2.662, 0.18, None),
    (-4.587, 0.64, 1.583),
    (2.754, 0.48, None),
    (5.445, 1.36, 1.5318),  # 5
    (-1.822, 0.91, None),
    (-0.859, 0.7, 1.5318),
    (-2.18, 0.2, None),
    (INF, 0.3, 1.51633),
    (INF, 0.299053, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7535659B2/example-4")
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
