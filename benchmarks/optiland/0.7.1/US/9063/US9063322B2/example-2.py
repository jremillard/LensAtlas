"""US9063322B2/example-2: zoom lens, 12 elements, 5.582 to 55.824 mm, f/3.08 to 5.83. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d5, d10, d16, d21
    1: (5.582, 3.08, 1.0, 14.86, 2.976, 1.0),
    2: (17.653, 4.48, 9.285, 7.208, 3.322, 5.706),
    3: (55.824, 5.83, 17.341, 0.8, 5.2, 6.545),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -2.6711e-03, -8.0942e-05, -9.8763e-06, 2.4835e-08),
    15: (0.0, -2.0109e-03, -5.3296e-05, -6.1076e-06, -1.4527e-08),
    17: (0.0, -1.8826e-03, -4.0225e-04, 1.6106e-04, -2.369e-05),
    18: (0.0, -4.6163e-03, -6.7027e-04, 2.5131e-04, -4.0598e-05),
}  # fmt: skip


def rows(d5, d10, d16, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (74.523984, 1.0, (2.00069, 25.46)),  # 1
        (33.050228, 3.5, (1.5924, 68.4)),
        (-62.707217, 0.1, None),
        (20.27098, 2.5, (1.5924, 68.4)),
        (58.159046, d5, None),  # 5
        (-82.092241, 0.6, (1.883, 40.8)),
        (6.736333, 2.0, None),
        (-26.721744, 0.6, (1.883, 40.8)),
        (6.437753, 2.2, (1.84666, 23.78)),
        (-48.074437, d10, None),  # 10
        (5.551186, 2.2, (1.5168, 64.2)),
        (-11.59611, 0.6, (2.00069, 25.46)),
        (-57.062529, 0.2, None),
        (13.18736, 1.0, (1.50957, 56.36)),
        (-16.278102, 1.068, None),  # 15
        (INF, d16, None),  # 16: stop
        (14.196261, 1.6, (1.50957, 56.36)),
        (-7.442067, 0.4, None),
        (-3.619089, 0.6, (1.883, 40.8)),
        (5.397045, 1.6, (1.58144, 40.89)),  # 20
        (-9.878848, d21, None),
        (INF, 0.9, (1.5168, 64.2)),
        (INF, 2.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9063322B2/example-2")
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
