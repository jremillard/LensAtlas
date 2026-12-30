"""Camera lens, 7 elements, 1 mm, f/1.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4
    7: (-1.0, -0.83271291),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.5399, 0.068682, 1.6725),  # 1
    (1.00221, 0.59256, None),
    (1.36189, 0.335195, 1.78705),
    (-4.22752, 0.00283, None),
    (0.95494, 0.400773, 1.78822),  # 5
    (1.14955, 0.164177, None),
    (6.75332, 0.044204, 1.58279),
    (0.66855, 0.172282, None),
    (-0.7957, 0.030467, 1.83037),
    (0.96306, 0.20915, 1.78826),  # 10
    (-0.78469, 0.002747, None),
    (1.28382, 0.11143, 1.7883),
    (-2.34904, 0.71429, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4089591A/example-4")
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
