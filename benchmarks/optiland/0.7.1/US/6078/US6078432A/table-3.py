"""Zoom lens, 9 elements, 23.26 to 86.84 mm, f/5.7 to 9.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d7, d15, d19
    1: (3.0, 1.3, 7.11, 4.24915),
    2: (4.61, 6.81, 1.6, 45.19878),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-0.007363, -0.0001145335, -6.579069e-07, -8.636244e-09, -5.264167e-11),
    15: (-0.6391096, 0.0001014806, 5.977515e-07, 1.170074e-08, 8.86074e-11),
    16: (-1.9675773, 5.422718e-05, 7.209337e-07, -1.660916e-09, -1.584739e-10),
    17: (0.3265417, -4.460307e-06, -4.084715e-07, -2.025643e-09, 3.211308e-11),
}  # fmt: skip


def rows(d6, d7, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (16.548, 1.88, 1.66845),  # 1
        (-141.093, 0.35, None),
        (-35.239, 1.01, 1.83421),
        (14.711, 0.1, None),
        (9.023, 1.93, 1.48749),  # 5
        (50.499, d6, None),
        (INF, d7, None),
        (-5.497, 1.0, 1.49762),
        (-6.683, 0.12, None),
        (12.552, 2.25, 1.48749),  # 10
        (-13.107, 0.1, None),
        (-48.136, 1.01, 1.83427),
        (25.917, 0.23, None),
        (45.855, 1.69, 1.6653),
        (-19.115, d15, None),  # 15
        (-8.553, 1.4, 1.49023),
        (-11.946, 0.64, None),
        (-9.622, 1.3, 1.67853),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6078432A/table-3")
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
print(json.dumps(out))
