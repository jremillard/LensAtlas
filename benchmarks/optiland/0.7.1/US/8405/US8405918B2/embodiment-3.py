"""US8405918B2/embodiment-3: zoom lens, 6 elements, 5.15 to 21.06 mm, f/3.05 to 6.86. Optiland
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
    1: (5.15, 3.05, 15.318, 4.084, 2.978),
    2: (10.41, 4.33, 5.671, 9.574, 2.531),
    3: (21.06, 6.86, 0.7, 19.508, 2.156),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, -1.52102e-04, -5e-06, 4.609524e-08, -7.22871e-09),
    4: (-1.0, -4.08076e-04, -4e-06, -1.766526e-07, -3.566716e-09),
    9: (-1.0, -6.1747e-03, -6.51564e-04, 6.3e-05, -7e-06),
    10: (-1.0, -2.58122e-03, -4.20533e-04, 6.5e-05, -3e-06),
    11: (-1.0, 6.77123e-04, -1.07281e-04, 7e-06, -1.367443e-07),
    12: (-1.0, 1.33929e-03, -1.53386e-04, 9e-06, -1.775684e-07),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-372.44, 0.6, (1.64, 60.2)),  # 1
        (6.3209, 2.115, None),
        (10.8782, 1.52, (1.63219, 23)),
        (19.0713, d4, None),
        (INF, -0.3, None),  # 5: stop
        (5.248, 2.521, (1.88047, 40.1)),
        (-6.8961, 0.7, (1.75211, 25.1)),
        (6.572, 0.7, None),
        (6.6271, 0.663, (1.5247, 56.2)),
        (5.8709, d10, None),  # 10
        (33.233, 1.6, (1.5247, 56.2)),
        (-12.8449, d12, None),
        (INF, 0.1, (1.45847, 67.8)),
        (INF, 0.0, None),
        (INF, 0.5, (1.56883, 56)),  # 15
        (INF, 0.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8405918B2/embodiment-3")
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
