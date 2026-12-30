"""Camera lens, 9 elements, 1 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4
    10: (-1.0, -0.6816726),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.368, 0.0667, 1.662),  # 1
    (0.912, 0.1425, None),
    (1.588, 0.0672, 1.435),
    (0.802, 0.4096, None),
    (1.129, 0.6026, 1.721),  # 5
    (-0.723, 0.0687, 1.73),
    (-1.88, 0.0014, None),
    (0.842, 0.0945, 1.731),
    (1.017, 0.186, None),
    (-2.439, 0.0455, 1.516),  # 10
    (1.086, 0.1476, None),
    (-1.205, 0.0343, 1.847),
    (1.3, 0.2574, 1.788),
    (-0.84, 0.002, None),
    (2.68, 0.1, 1.788),  # 15
    (-3.65657, 1.0336, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3915558A/example-3")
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
