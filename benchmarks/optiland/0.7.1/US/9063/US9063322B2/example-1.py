"""US9063322B2/example-1: zoom lens, 12 elements, 5.661 to 56.614 mm, f/2.83 to 5.91. Optiland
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
    1: (5.661, 2.83, 1.0, 14.726, 3.112, 1.0),
    2: (17.903, 4.54, 8.985, 7.235, 3.456, 5.887),
    3: (56.614, 5.91, 16.623, 0.8, 5.566, 6.897),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    14: (0.0, -2.0689e-03, 3.8147e-03, -9.2052e-03, 7.7691e-03, -4.0019e-03, 1.2109e-03, -2.0417e-04, 1.4526e-05),
    15: (0.0, 0.0, -1.657e-03, 0.0, -3.7118e-05, 0.0, -4.944e-06, 0.0, -1.2738e-08),
    17: (0.0, 0.0, -2.2611e-03, 0.0, -7.4913e-04, 0.0, 2.9531e-04, 0.0, -5.0926e-05),
    18: (0.0, -7.4573e-03, 1.0013e-02, -2.4553e-02, 3.7743e-02, -4.3187e-02, 2.8636e-02, -9.6849e-03, 1.2812e-03),
}  # fmt: skip


def rows(d5, d10, d16, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (82.574161, 1.0, (2.00069, 25.46)),  # 1
        (33.851722, 3.5, (1.5924, 68.4)),
        (-58.107266, 0.1, None),
        (20.719807, 2.5, (1.5924, 68.4)),
        (69.28104, d5, None),  # 5
        (-70.871893, 0.6, (1.883, 40.8)),
        (6.821939, 2.0, None),
        (-27.934254, 0.6, (1.883, 40.8)),
        (6.279334, 2.2, (1.84666, 23.78)),
        (-54.898934, d10, None),  # 10
        (5.604211, 2.2, (1.5168, 64.2)),
        (-11.702347, 0.6, (2.00069, 25.46)),
        (-57.724423, 0.2, None),
        (12.320857, 1.0, (1.50957, 56.36)),
        (-17.201229, 1.07, None),  # 15
        (INF, d16, None),  # 16: stop
        (20.871946, 1.6, (1.50957, 56.36)),
        (-5.996654, 0.4, None),
        (-3.508368, 0.6, (1.883, 40.8)),
        (5.502244, 1.6, (1.58144, 40.89)),  # 20
        (-9.893763, d21, None),
        (INF, 0.9, (1.5168, 64.2)),
        (INF, 2.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9063322B2/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
