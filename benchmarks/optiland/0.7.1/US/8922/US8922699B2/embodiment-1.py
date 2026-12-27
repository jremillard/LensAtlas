"""US8922699B2/embodiment-1: zoom lens, 16 elements, 24.73 to 135.84 mm, f/3.56 to 4.09. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d22, d25
    1: (24.73, 3.56, 1.2, 25.813, 0.995, 13.169),
    2: (57.95, 3.94, 14.459, 12.554, 5.844, 8.321),
    3: (135.84, 4.09, 24.513, 2.5, 4.921, 9.244),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 7.51649e-06, 1.88189e-08, -3.35896e-10, 1.70812e-12),
    7: (0.0, 9.34183e-06, 6.78785e-08, 0.0, 0.0),
    15: (-1.8468, 1.99795e-05, 2.64406e-08, 1.20961e-10, -9.3543e-14),
    16: (0.0, 2.34722e-05, 2.73665e-08, 0.0, 0.0),
    17: (0.0, -1.08635e-05, 1.43805e-08, -1.98631e-10, 7.77164e-13),
    25: (0.0, -1.22922e-05, -7.24901e-08, 4.90204e-10, -6.74339e-12),
}  # fmt: skip


def rows(d5, d13, d22, d25):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (60.6212, 1.4, (1.92068, 24.3)),  # 1
        (39.5066, 8.019, (1.497, 81.6)),
        (-390.3955, 0.3, None),
        (37.1552, 5.166, (1.6516, 58.4)),
        (170.6385, d5, None),  # 5
        (63.3367, 1.1, (1.88202, 37.2)),
        (14.5368, 4.63, None),
        (-31.4947, 0.8, (2.001, 29.1)),
        (128.0443, 0.5, None),
        (31.1609, 2.569, (2.10655, 17.1)),  # 10
        (-64.6368, 0.858, None),
        (-24.656, 0.8, (1.83481, 42.7)),
        (81.9313, d13, None),
        (INF, 1.2, None),  # 14: stop
        (19.9195, 3.414, (1.59201, 67)),  # 15
        (-422.5284, 2.5, None),
        (39.2872, 4.273, (1.61881, 63.9)),
        (-27.1333, 0.8, (1.78472, 25.7)),
        (-54.2666, 0.5, None),
        (33.1274, 0.8, (1.90366, 31.3)),  # 20
        (12.1275, 4.274, (1.51742, 52.2)),
        (-44.2412, d22, None),
        (85.3683, 2.95, (1.80518, 25.5)),
        (-17.5672, 0.8, (1.85135, 40.1)),
        (18.0949, d25, None),  # 25
        (64.3181, 4.011, (1.53172, 48.8)),
        (-25.7154, 0.6, None),
        (-20.341, 1.1, (2.001, 29.1)),
        (-37.7531, 19.457, None),
        (INF, 2.0, (1.5168, 64.2)),  # 30
        (INF, 2.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8922699B2/embodiment-1")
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
