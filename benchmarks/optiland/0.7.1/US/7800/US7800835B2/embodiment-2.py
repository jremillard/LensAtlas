"""US7800835B2/embodiment-2: zoom lens, 9 elements, 18.5 to 53.5 mm, f/3.59 to 5.77. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d17
    1: (18.5, 3.59, 43.1912, 38.734855),
    2: (31.52, 4.56, 18.6359, 52.939131),
    3: (53.5, 5.77, 4.2964, 76.931439),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.7778e-05, -3.7902e-07, 1.5664e-09, -2.7367e-12),
    4: (-0.6179, 3.3097e-05, -5.7868e-07, 2.5885e-09, -5.1844e-12),
    14: (0.0, 7.0259e-05, 2.6014e-07, -1.8124e-10, 1.4396e-11),
}  # fmt: skip


def rows(d6, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (72.9357, 1.7, (1.7725, 49.6)),  # 1
        (18.0216, 0.7235, None),
        (17.7152, 2.2, (1.529962, 55.8)),
        (11.9093, 9.9873, None),
        (23.4743, 3.3666, (1.846663, 23.7)),  # 5
        (32.5433, d6, None),
        (18.1222, 4.5367, (1.51742, 52.1)),
        (-367.1211, 2.0, None),
        (INF, 1.0, None),  # 9: stop
        (21.612, 3.7954, (1.496997, 81.6)),  # 10
        (-32.4448, 1.0, (1.834001, 37.3)),
        (25.9333, 1.9302, None),
        (-237.9522, 1.4617, (1.529962, 55.8)),
        (-46.2113, 2.6984, None),
        (-21.7033, 1.0, (1.806099, 33.2)),  # 15
        (-28.7809, 2.2292, (1.487489, 70.4)),
        (-14.5574, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7800835B2/embodiment-2")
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
