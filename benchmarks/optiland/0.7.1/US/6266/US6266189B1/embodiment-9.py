"""Zoom lens, 13 elements, 22.6 to 78 mm, f/4.1 to 6.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d24
    1: (1.845, 10.332, 5.3, 33.866503),
    2: (14.591, 3.957, 2.063, 52.620251),
    3: (25.237, 2.0, 1.0, 59.089402),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (0.0, -0.00010446, -3.4881e-07, -5.6963e-10, -1.4711e-11, -8.9025e-16),
}  # fmt: skip


def rows(d5, d13, d19, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (69.769, 1.3, 1.8335),  # 1
        (45.196, 6.55, 1.58913),
        (-397.682, 0.1, None),
        (36.176, 4.25, 1.713),
        (44.734, d5, None),  # 5
        (123.224, 1.1, 1.8042),
        (11.538, 4.4, None),
        (-72.748, 0.95, 1.7545),
        (26.505, 0.3, None),
        (17.282, 3.7, 1.75),  # 10
        (-51.639, 0.94, None),
        (-28.103, 1.3, 1.6968),
        (64.162, d13, None),
        (INF, 0.5, None),
        (21.611, 3.31, 1.62041),  # 15
        (-68.274, 0.11, None),
        (24.544, 4.71, 1.51742),
        (-13.473, 1.36, 1.80741),
        (80.836, d19, None),
        (27.647, 4.82, 1.51823),  # 20
        (-19.138, 1.47, None),
        (1610.591, 0.1, 1.5179),
        (-292.156, 1.4, 1.805),
        (42.444, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6266189B1/embodiment-9")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
