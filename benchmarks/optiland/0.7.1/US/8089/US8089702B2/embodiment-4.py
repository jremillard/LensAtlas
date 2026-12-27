"""US8089702B2/embodiment-4: zoom lens, 11 elements, 6.452 to 23.998 mm, f/3.66 to 4.87. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d13, d17, d20
    1: (6.452, 3.66, 0.5, 6.283, 7.71, 1.41),
    2: (11.095, 3.86, 3.637, 3.146, 4.976, 4.144),
    3: (23.998, 4.87, 6.383, 0.4, 0.692, 8.428),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.357, -8.699e-05, 8.149e-07, -1.599e-08, -1.437e-09),
    6: (-0.393, 1.591e-05, 2.048e-06, -8.258e-08, -5.81e-12),
    7: (0.0, -4.497e-04, 9.678e-05, -6.634e-06, 2.153e-07),
    8: (0.0, -1.143e-03, 9.652e-05, -5.147e-06, 2.086e-07),
    14: (-1.561, -1.1e-04, 2.478e-05, -3.208e-07, 1.441e-07),
    15: (-1.391, 7.858e-05, 2.437e-05, -4.808e-07, 1.554e-07),
    18: (0.0, -1.908e-04, 4.399e-06, -4.306e-07, 1.996e-08),
}  # fmt: skip


def rows(d6, d13, d17, d20):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (34.215, 0.6, (1.92286, 20.9)),  # 1: stop
        (10.751, 1.55, None),
        (INF, 7.9, (1.90366, 42.984)),
        (INF, 0.2, None),
        (10.682, 2.207, (1.6935, 53.2)),  # 5
        (-21.178, d6, None),
        (-60.002, 0.6, (1.85135, 40.1)),
        (6.25, 0.709, None),
        (-74.839, 0.43, (1.883, 40.8)),
        (7.153, 1.463, (1.84666, 23.8)),  # 10
        (-12.18, 0.296, None),
        (-6.724, 0.43, (1.883, 40.8)),
        (-216.455, d13, None),
        (13.02, 1.399, (1.58313, 59.5)),
        (-12.311, 0.2, None),  # 15
        (INF, 1.5, None),
        (INF, d17, None),
        (12.511, 1.993, (1.58313, 59.5)),
        (-6.573, 0.43, (1.71736, 29.5)),
        (-12.457, d20, None),  # 20
        (16.782, 0.43, (2.00069, 25.5)),
        (5.958, 1.7, None),
        (9.153, 1.801, (1.48749, 70.4)),
        (-205.292, 6.769, None),
        (INF, 0.8, (1.5168, 64.2)),  # 25
        (INF, 3.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8089702B2/embodiment-4")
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
