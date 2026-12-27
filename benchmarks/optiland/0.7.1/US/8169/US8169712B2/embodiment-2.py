"""US8169712B2/embodiment-2: zoom lens, 13 elements, 5.15 to 106.7 mm, f/2.87 to 5.96. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13  # not given in the patent

POSITIONS = {  # focal length, F-number, d5, d12, d20, d23, d27
    1: (5.15, 2.87, 0.7, 32.0, 10.85, 4.48, 0.429728),
    2: (25.0, 3.81, 18.98, 10.1, 15.74, 10.87, 0.436405),
    3: (106.7, 5.96, 28.04, 1.5, 40.44, 3.53, 0.424428),
}

ASPHERES = {  # surface: K, A4
    14: (-0.00282982, -5.49988e-05),
}  # fmt: skip


def rows(d5, d12, d20, d23, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (44.461, 1.0, (1.92286, 20.9)),  # 1
        (33.762, 4.78, (1.497, 81.6)),
        (-234.563, 0.15, None),
        (30.672, 2.58, (1.60311, 60.7)),
        (66.369, d5, None),  # 5
        (66.294, 0.8, (1.90366, 31.3)),
        (7.642, 4.82, None),
        (-20.824, 1.0, (1.7725, 49.6)),
        (123.501, 0.1, None),
        (17.636, 2.12, (1.94595, 18)),  # 10
        (-112.948, 0.8, (1.83481, 42.7)),
        (35.497, d12, None),
        (INF, 1.0, None),  # 13: stop
        (9.11, 1.94, (1.8047, 40.9)),
        (300.0, 0.37, None),  # 15
        (12.263, 1.9, (1.497, 81.6)),
        (-15.189, 0.5, (1.8061, 33.3)),
        (7.331, 0.85, None),
        (36.798, 1.59, (1.497, 81.6)),
        (-17.021, d20, None),  # 20
        (12.184, 2.08, (1.48749, 70.4)),
        (-67.112, 0.6, (1.76182, 26.6)),
        (81.839, d23, None),
        (INF, 0.3, (1.5168, 64.2)),
        (INF, 0.3, None),  # 25
        (INF, 0.5, (1.5168, 64.2)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8169712B2/embodiment-2")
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
