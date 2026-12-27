"""US7307797B2/embodiment-8: zoom lens, 12 elements, 5.55 to 53.24 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d14, d20, d22, d27; F/4 is assumed, no result depends on it
    1: (5.55, 4.0, 1.7776, 19.7024, 6.4473, 8.4841, 1.095868),
    2: (17.24, 4.0, 10.6812, 7.4376, 8.8724, 18.3238, 1.052347),
    3: (53.24, 4.0, 20.114, 1.5, 18.0, 15.1335, 1.101399),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-5.1214, 2.1879e-04, 2.8061e-06, -2.6918e-08, 1.7724e-09),
    18: (0.0, -2.5395e-04, -2.6126e-06, -1.5953e-07, 2.6553e-09),
    21: (0.24552, -7.0577e-05, 3.758e-07, -2.0239e-08, 1.7546e-10),
}  # fmt: skip


def rows(d5, d14, d20, d22, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (42.13, 0.95, (1.84666, 23.78)),  # 1
        (24.853, 4.5, (1.48749, 70.45)),
        (INF, 0.15, None),
        (25.187, 3.0, (1.7725, 49.65)),
        (94.92, d5, None),  # 5
        (94.92, 0.6305, (1.83481, 42.72)),
        (6.014, 3.5532, None),
        (INF, 4.365, (1.62299, 58.17)),
        (INF, 4.365, (1.62299, 58.17)),
        (INF, 0.307, None),  # 10
        (-19.577, 0.6984, (1.60602, 57.44)),
        (16.652, 0.3012, None),
        (36.72, 1.94, (1.84666, 23.78)),
        (-27.011, d14, None),  # 14: stop
        (INF, 1.746, None),  # 15
        (9.622, 1.94, (1.8061, 40.73)),
        (213.444, 2.1637, None),
        (11.396, 1.94, (1.66547, 55.18)),
        (-14.883, 0.582, (1.80518, 25.46)),
        (6.965, d20, None),  # 20
        (12.084, 1.649, (1.51443, 63.28)),
        (27.615, d22, None),
        (13.538, 2.231, (1.6968, 55.48)),
        (-13.538, 0.582, (1.7552, 27.52)),
        (-31.899, 0.8859, None),  # 25
        (INF, 0.9, (1.5168, 64.2)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7307797B2/embodiment-8")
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
