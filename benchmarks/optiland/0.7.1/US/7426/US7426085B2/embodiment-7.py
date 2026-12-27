"""US7426085B2/embodiment-7: zoom lens, 12 elements, 5.6 to 55.93 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d13, d19, d21, d26; F/4 is assumed, no result depends on it
    1: (5.6, 4.0, 0.6, 20.267, 5.526, 10.599, 1.079937),
    2: (17.78, 4.0, 12.574, 7.84, 8.652, 19.899, 1.059977),
    3: (55.93, 4.0, 23.811, 2.1, 16.101, 18.19, 1.052797),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (2.22313, -7.05665e-05, -1.97008e-07, 1.70601e-09, -1.1047e-09),
    15: (0.33721, -1.01046e-04, 2.1424e-07, -4.25979e-08, 6.80283e-10),
    20: (0.163894, -8.99328e-05, 4.44281e-07, -1.57646e-08, -7.6351e-11),
}  # fmt: skip


def rows(d5, d13, d19, d21, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (36.244, 1.0, (1.84666, 23.78)),  # 1
        (25.6, 4.6, (1.497, 81.61)),
        (INF, 0.15, None),
        (33.555, 3.466, (1.7725, 49.65)),
        (88.232, d5, None),  # 5
        (88.232, 0.65, (1.834, 37.35)),
        (7.251, 2.602, None),
        (INF, 9.0, (1.62299, 58.11)),
        (INF, 0.756, None),
        (-17.065, 0.8, (1.6516, 58.44)),  # 10
        (21.795, 0.65, None),
        (202.579, 1.9, (2.0017, 20.65)),
        (-27.925, d13, None),  # 13: stop
        (INF, 1.8, None),
        (11.307, 2.044, (1.74993, 45.37)),  # 15
        (-208.237, 2.797, None),
        (10.178, 1.778, (1.6516, 58.44)),
        (-111.193, 0.622, (1.80518, 25.46)),
        (6.726, d19, None),
        (11.582, 1.8, (1.5145, 63.05)),  # 20
        (53.706, d21, None),
        (13.644, 2.15, (1.6968, 55.48)),
        (-13.644, 0.6, (1.80518, 25.46)),
        (-59.885, 0.5, None),
        (INF, 0.9, (1.5168, 64.2)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7426085B2/embodiment-7")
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
