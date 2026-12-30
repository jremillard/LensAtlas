"""Camera lens, 8 elements, 1 mm, f/1.4. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4
    9: (-1.0, -0.7091477),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.4168, 0.06664, 1.5814),  # 1
    (0.9717, 0.24624, None),
    (1.7468, 0.07661, 1.4645),
    (0.8874, 0.36996, None),
    (1.2616, 0.41826, 1.713),  # 5
    (-2.0567, 0.00144, None),
    (0.8957, 0.23761, 1.713),
    (1.0042, 0.18149, None),
    (-3.7242, 0.13173, 1.4645),
    (1.037, 0.12334, None),  # 10
    (-1.7566, 0.02709, 1.8467),
    (0.8323, 0.23932, 1.7883),
    (-1.0578, 0.0017, None),
    (6.288, 0.10385, 1.7883),
    (-1.75655, 0.98631, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3915558A/example-7")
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
