"""US7426085B2/embodiment-12: zoom lens, 12 elements, 5.6 to 55.92 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, d5, d11, d17, d19, d24; F/4 is assumed, no result depends on it
    1: (5.6, 4.0, 0.6, 23.928, 4.482, 9.787, 1.090489),
    2: (17.77, 4.0, 11.503, 8.932, 10.595, 18.67, 1.097608),
    3: (55.92, 4.0, 24.26, 1.867, 15.187, 21.143, 1.09412),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -3.17619e-04, 4.00225e-06, -3.61249e-07, 6.75321e-09),
    13: (0.0, -6.93182e-05, 3.5024e-07, -3.73254e-08, 5.84032e-10),
    18: (0.0, -6.18889e-05, 3.97368e-07, 3.14618e-08, -1.22505e-09),
}  # fmt: skip


def rows(d5, d11, d17, d19, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (46.262, 1.0, (1.84666, 23.78)),  # 1
        (29.073, 5.0, (1.48749, 70.45)),
        (INF, 0.15, None),
        (34.129, 3.45, (1.7725, 49.65)),
        (131.374, d5, None),  # 5
        (131.374, 0.622, (1.835, 42.97)),
        (7.415, 3.107, None),
        (INF, 9.955, (1.60602, 57.44)),
        (8.982, 0.889, None),
        (14.445, 1.956, (1.84666, 23.78)),  # 10
        (124.554, d11, None),  # 11: stop
        (INF, 1.6, None),
        (11.406, 2.222, (1.74993, 45.37)),
        (-179.729, 2.364, None),
        (9.109, 1.778, (1.6516, 58.44)),  # 15
        (51.305, 0.622, (1.84666, 23.78)),
        (6.386, d17, None),
        (12.858, 2.0, (1.48749, 70.45)),
        (50.758, d19, None),
        (18.068, 2.178, (1.6968, 55.48)),  # 20
        (-18.068, 0.622, (1.8061, 40.73)),
        (-86.793, 0.5, None),
        (INF, 0.9, (1.5168, 64.2)),
        (INF, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7426085B2/embodiment-12")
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
