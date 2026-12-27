"""US9128275B2/example-3: zoom lens, 9 elements, 6.09 to 17.8 mm, f/1.45 to 2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, d8, d9, d18
    1: (6.09, 1.45, 20.85, 8.55, 1.0),
    2: (12.19, 1.9, 4.91, 4.36, 5.19),
    3: (17.8, 2.44, 2.43, 0.5, 9.05),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    10: (-0.16863, 1.38442e-04, -3.64273e-04, 2.14069e-04, -1.07462e-04, 1.84832e-05, 2.90869e-06, -2.18967e-06, 5.64154e-07, -7.38077e-08, -1.62232e-09, 1.71311e-09, -8.19774e-11, -1.94415e-11, 1.68518e-12),
    11: (3.46706, 1.40655e-04, 1.29995e-04, 1.95984e-05, 2.9702e-05, -3.21623e-05, 7.68826e-06, 7.36761e-07, -4.50691e-07, 1.23593e-08, 6.97463e-09, 6.01839e-10, -2.25918e-10, 2.34512e-12, 1.16817e-12),
}  # fmt: skip


def rows(d8, d9, d18):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (28.5819, 6.12, (1.7725, 49.6)),  # 1
        (258.4465, 1.79, None),
        (-385.0637, 1.05, (1.51742, 52.43)),
        (8.6965, 5.74, None),
        (-22.3123, 0.86, (1.5927, 35.31)),  # 5
        (22.3123, 0.77, None),
        (17.9934, 2.8, (1.95906, 17.47)),
        (36.0751, d8, None),
        (INF, d9, None),  # 9: stop
        (8.6892, 5.15, (1.56867, 58.27)),  # 10
        (-19.8167, 0.15, None),
        (75.2262, 0.8, (1.738, 32.26)),
        (7.632, 3.7, (1.497, 81.54)),
        (-21.8661, 0.62, None),
        (-50.5326, 1.01, (1.738, 32.26)),  # 15
        (7.0025, 0.58, None),
        (8.6989, 2.95, (1.90366, 31.32)),
        (-167.1435, d18, None),
        (INF, 1.5, (1.51633, 64.14)),
        (INF, 6.31, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9128275B2/example-3")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
print(json.dumps(out))
