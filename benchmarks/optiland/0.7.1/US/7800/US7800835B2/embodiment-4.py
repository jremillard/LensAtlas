"""US7800835B2/embodiment-4: zoom lens, 8 elements, 18.5 to 53.5 mm, f/3.6 to 5.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d16
    1: (18.5, 3.6, 41.6817, 37.04304),
    2: (31.52, 4.6, 16.9231, 50.802138),
    3: (53.5, 5.76, 2.47, 74.029818),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.89e-05, 1.7906e-08, -9.8843e-11, 1.5008e-13),
    4: (-1.0139, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 5.8947e-05, -4.7675e-09, 2.3015e-09, -1.2841e-11),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (69.9988, 1.7, (1.7725, 49.6)),  # 1
        (17.9114, 2.7388, None),
        (18.4919, 2.0, (1.529962, 55.8)),
        (12.2427, 9.5136, None),
        (25.785, 3.1109, (1.846663, 23.7)),  # 5
        (38.3592, d6, None),
        (19.6539, 3.7853, (1.603111, 60.6)),
        (-508.0815, 3.0222, None),
        (INF, 2.0, None),  # 9: stop
        (22.2449, 3.607, (1.487489, 70.4)),  # 10
        (-21.6354, 1.0, (1.834001, 37.3)),
        (25.9142, 1.7543, None),
        (733.9116, 1.0, (1.529962, 55.8)),
        (-81.3911, 2.6716, None),
        (-25.727, 2.0, (1.516798, 64.1)),  # 15
        (-15.0183, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7800835B2/embodiment-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
