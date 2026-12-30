"""Camera lens, 10 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-1.0, 0.1637834, 0.001279149, 0.0001687399, 2.49306e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.7549, 0.1224, 1.691),  # 1
    (1.171, 0.5516, None),
    (3.532, 0.2765, 1.8052),
    (-317.02, 0.003, None),
    (2.462, 0.0744, 1.713),  # 5
    (0.8898, 0.4677, None),
    (-5.0772, 0.8062, 1.713),
    (-0.8937, 0.0656, 1.5731),
    (-2.9405, 0.1064, None),
    (1.0377, 0.0546, 1.691),  # 10
    (0.6213, 0.2085, None),
    (0.9028, 0.6039, 1.5481),
    (-1.0353, 0.1531, None),
    (-1.0857, 0.4305, 1.7847),
    (3.6924, 0.0591, None),  # 15
    (-2.2744, 0.1046, 1.5038),
    (-0.8466, 0.0027, None),
    (-2.6585, 0.1112, 1.6127),
    (-1.0537, 1.862, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3864026A/example-2")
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
