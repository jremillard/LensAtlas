"""Telephoto lens, 3 elements, 26 to 48.88 mm, f/6.25 to 11.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6
    1: (19.7362, 5.125216),
    2: (14.2619, 17.020977),
    3: (10.7677, 31.295713),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (3.403018, -0.000581227, 4.00968e-05, -4.19346e-07, -2.82534e-08),
    2: (-30.0, -0.000266642, 7.39178e-05, 1.06483e-06, -9.45604e-09),
    3: (-20.0, -0.000436215, 2.99602e-05, 2.92548e-06, -1.24737e-07),
    4: (0.045604, -0.000174575, -6.87441e-06, 8.37282e-07, -4.24955e-08),
    6: (-32.72678, 1.124e-05, -4.77644e-08, -7.16616e-10, 3.40947e-12),
}  # fmt: skip


def rows(d4, d6):
    """Surfaces 1 to 6: radius, thickness, index."""
    return [
        (-16.4866, 1.52301, 1.776099),  # 1
        (1000.0, 0.995683, None),
        (63.3212, 3.0, 1.5168),
        (-6.92786, d4, None),
        (-12.5532, 1.0, 1.642041),  # 5
        (-71.5476, d6, None),  # 6
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6147813A/example-3")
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
