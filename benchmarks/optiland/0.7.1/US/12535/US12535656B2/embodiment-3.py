"""Infrared projection lens of three plastic lenses, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.94  # um
STOP = 1
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-16.858, 0.043414, -1.5241, 10.316, -36.201, 62.641, -42.202),
    3: (0.7535, 0.034694, -0.1472, 0.44315, -0.48058, 0.24363, 0.049871),
    4: (-0.85909, 0.0042785, -0.16306, 0.84942, -1.5491, 1.4671, -0.48101),
    5: (-1.027, 0.012799, -0.069857, 0.11359, -0.099126, 0.04237, -0.0066362),
    6: (-6.5932, 0.039003, -0.013108, 0.00062268, 0.00081689, -0.00019579, 1.3778e-05),
    7: (54.783, -0.042086, 0.035109, -0.017791, 0.0049103, -0.00068077, 3.7752e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.129, None),  # 1
    (-7.033, 1.025, 1.5257),
    (-1.429, 0.564, None),
    (-0.611, 0.954, 1.5257),
    (-0.996, 0.041, None),  # 5
    (2.913, 1.815, 1.5257),
    (-18.867, 1.793, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12535656B2/embodiment-3")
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
out["image"] = focus(lens)
print(json.dumps(out))
