"""Camera lens, 9 elements, 1 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, 1.61902, -0.336504, 90.6181),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.5651, 0.1269, 1.83481),  # 1
    (3.1783, 0.0024, None),
    (0.5337, 0.0391, 2.00272),
    (0.6402, 0.0447, None),
    (1.8063, 0.0242, 1.84666),  # 5
    (0.3201, 0.1009, 1.525),
    (1.308, 0.0502, None),
    (INF, 0.0242, None),
    (1.5818, 0.0145, 1.56732),
    (0.3989, 0.2505, None),  # 10
    (0.5618, 0.0527, 1.8042),
    (-2.3773, 0.0218, None),
    (-8.6592, 0.0145, 1.69895),
    (0.5301, 0.0667, None),
    (0.8749, 0.0714, 2.001),  # 15
    (-0.7653, 0.0321, None),
    (-0.5793, 0.0145, 1.72825),
    (1.6181, 0.285104, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9081166B2/embodiment-6")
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
