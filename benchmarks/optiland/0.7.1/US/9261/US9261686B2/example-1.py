"""US9261686B2/example-1: zoom lens, 10 elements, 28.81 to 72.69 mm, f/3.55 to 5.75. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d16, d18
    1: (28.81, 3.55, 33.78, 2.998, 5.048),
    2: (43.47, 4.22, 15.762, 6.724, 11.203),
    3: (72.69, 5.75, 1.2, 13.235, 22.519),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -8.14565e-06, -4.14593e-08, 9.02976e-11),
    8: (0.0, 1.25581e-05, -5.08445e-08, 1.6934e-10),
    13: (0.0, -1.00687e-05, -2.06031e-07, 1.43491e-09),
    14: (0.0, -1.64112e-05, -1.83252e-07, 9.62419e-10),
    17: (0.0, 2.92968e-07, 9.06442e-08, -3.68272e-10),
    18: (0.0, 1.5258e-05, 1.90241e-08, -2.2408e-10),
}  # fmt: skip


def rows(d6, d16, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (38.7524, 1.5, (1.8348, 42.72)),  # 1
        (19.0709, 8.365, None),
        (-160.2378, 1.5, (1.8348, 42.72)),
        (77.2316, 1.946, None),
        (34.4849, 2.295, (1.9229, 20.88)),  # 5
        (60.0, d6, None),
        (24.064, 4.207, (1.6935, 53.2)),
        (-50.6135, 4.141, None),
        (INF, 0.0, None),  # 9: stop
        (84.9305, 2.78, (1.497, 81.61)),  # 10
        (-24.0369, 1.0, (1.699, 30.05)),
        (22.2058, 4.5, None),
        (-126.2352, 2.041, (1.6889, 31.16)),
        (-24.943, 2.0, None),
        (43.7447, 1.815, (1.4875, 70.44)),  # 15
        (466.9435, d16, None),
        (-165.0805, 0.8, (1.8061, 40.73)),
        (34.9636, d18, None),
        (-59.1078, 3.077, (1.6034, 38.01)),
        (-31.95, 27.706, None),  # 20
        (INF, 2.5, (1.5168, 64.2)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9261686B2/example-1")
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
