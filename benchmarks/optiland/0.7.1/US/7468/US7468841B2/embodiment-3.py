"""US7468841B2/embodiment-3: zoom lens, 8 elements, 5.45 to 20.71 mm, f/2.9 to 4.88. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, d5, d11, d15
    1: (5.45, 2.9, 27.966, 2.201, 2.589),
    2: (10.38, 3.56, 10.81, 2.736, 7.216),
    3: (20.71, 4.88, 1.195, 4.157, 15.548),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -1.16136e-04, -1.4239e-06, 9.10122e-09, -4.3752e-10),
    10: (0.0, -1.30241e-04, -1.80468e-06, -1.23733e-07, 2.71888e-09),
    14: (0.0, -1.83379e-04, -1.79509e-06, 9.80836e-08, -3.67018e-09),
}  # fmt: skip


def rows(d5, d11, d15):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (76.895, 1.0, (1.8061, 40.7)),  # 1
        (8.722, 4.205, None),
        (19.151, 1.254, (1.7433, 49.2)),
        (9.31, 2.5, (1.84666, 23.8)),
        (17.568, d5, None),  # 5
        (14.767, 2.5, (1.7433, 49.2)),
        (-16.3, 0.45, (1.84666, 23.8)),
        (-67.902, 1.0, None),
        (INF, 2.0, None),  # 9: stop
        (6.84, 1.353, (1.58913, 61.3)),  # 10
        (23.683, d11, None),
        (16.592, 0.5, (1.90366, 29.5)),
        (5.281, 5.46, None),
        (8.626, 2.242, (1.48749, 70.4)),
        (-149.678, d15, None),  # 15
        (INF, 2.3, (1.5168, 64.2)),
        (INF, 0.7, None),
        (INF, 0.5, (1.5168, 64.2)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7468841B2/embodiment-3")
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
