"""US7880974B2/embodiment-4: zoom lens, 6 elements, 3.71 to 14.1 mm, f/2.89 to 5.83. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (3.71, 2.89, 15.179, 4.014, 1.9),
    2: (7.22, 3.8, 5.27, 7.717, 2.374),
    3: (14.1, 5.83, 0.826, 16.597, 1.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.59884e-04, -3.72197e-06, 7.91757e-08, -6.20424e-10),
    2: (-0.812109, -2.81792e-04, 5.87018e-05, -2.39167e-06, 4.42154e-08),
    3: (2.10615, -6.55595e-04, 2.96301e-05, -1.37344e-06, 6.73062e-09),
    4: (12.0906, -4.78671e-04, 2.28519e-05, -1.42379e-06, 1.259e-08),
    6: (0.0, -1.87629e-03, -1.24179e-04, 6.58784e-06, -1.88322e-06),
    7: (0.0, -2.42967e-04, -1.7379e-04, 2.38709e-05, -3.4637e-06),
    11: (0.0, 1.75855e-03, -1.22088e-04, 5.57392e-06, -1.26236e-07),
    12: (0.0, 3.05623e-03, -1.77526e-04, 6.43656e-06, -1.28821e-07),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 1.005, (1.85135, 40.1)),  # 1
        (5.43, 2.422, None),
        (10.253, 2.073, (2.00178, 19.3)),
        (20.11, d4, None),
        (INF, 0.0, None),  # 5: stop
        (6.267, 2.107, (1.62263, 58.2)),
        (-10.967, 0.1, None),
        (12.578, 1.293, (1.883, 40.8)),
        (-6.283, 0.4, (1.69895, 30.1)),
        (3.754, d10, None),  # 10
        (17.651, 1.787, (1.61881, 63.9)),
        (-18.654, d12, None),
        (INF, 0.3, (1.51872, 64.2)),
        (INF, 0.72, None),
        (INF, 0.5, (1.51872, 64.2)),  # 15
        (INF, 0.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7880974B2/embodiment-4")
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
