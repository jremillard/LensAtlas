"""Camera lens, 9 elements, 1 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4
    11: (-1.0, -0.7934085),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.3325, 0.06327, 1.5827),  # 1
    (0.9281, 0.32654, None),
    (1.3301, 0.09243, 1.5481),
    (0.9281, 0.33507, None),
    (1.3016, 0.18569, 1.713),  # 5
    (-11.273, 0.08308, None),
    (-47.565, 0.1348, 1.713),
    (-2.0928, 0.00138, None),
    (0.7809, 0.18377, 1.713),
    (0.8332, 0.23576, None),  # 10
    (-6.91, 0.06768, 1.5481),
    (1.1271, 0.12765, None),
    (-1.1854, 0.04429, 1.8467),
    (1.3987, 0.19917, 1.7883),
    (-0.9416, 0.01706, None),  # 15
    (8.825, 0.10536, 1.7883),
    (-1.50293, 0.98567, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3915558A/example-8")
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
