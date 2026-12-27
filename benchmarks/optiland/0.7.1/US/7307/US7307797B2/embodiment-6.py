"""US7307797B2/embodiment-6: zoom lens, 12 elements, 5.72 to 54.91 mm. Optiland 0.7.1.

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
    1: (5.72, 4.0, 1.907, 20.3013, 6.9473, 8.7132, 1.088386),
    2: (17.78, 4.0, 11.0972, 7.3686, 10.535, 18.0582, 1.049923),
    3: (54.91, 4.0, 20.8191, 1.5, 20.0138, 14.4466, 1.092712),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-2.5004, 1.3852e-04, 1.9875e-06, -3.6336e-08, 1.9112e-09),
    18: (0.0, -2.0999e-04, -1.7665e-06, -1.4733e-07, 3.11e-09),
    21: (-0.27652, -3.4717e-05, 7.8066e-07, -3.0819e-08, 5.2779e-10),
}  # fmt: skip


def rows(d5, d14, d20, d22, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (43.235, 1.0, (1.84666, 23.78)),  # 1
        (26.81, 4.7, (1.497, 81.61)),
        (INF, 0.15, None),
        (26.098, 3.1, (1.7725, 49.65)),
        (85.264, d5, None),  # 5
        (85.264, 0.65, (1.83481, 42.72)),
        (6.2, 3.504, None),
        (INF, 4.5, (1.62299, 58.17)),
        (INF, 4.5, (1.62299, 58.17)),
        (INF, 0.524, None),  # 10
        (-14.854, 0.72, (1.66547, 55.18)),
        (27.893, 0.297, None),
        (138.643, 2.0, (1.84666, 23.78)),
        (-18.386, d14, None),  # 14: stop
        (INF, 1.8, None),  # 15
        (10.312, 2.0, (1.8061, 40.73)),
        (243.603, 2.472, None),
        (11.465, 2.0, (1.66547, 55.18)),
        (-15.089, 0.6, (1.80518, 25.46)),
        (7.416, d20, None),  # 20
        (11.951, 1.7, (1.51443, 63.28)),
        (27.633, d22, None),
        (13.7, 2.3, (1.6968, 55.48)),
        (-13.7, 0.6, (1.7552, 27.52)),
        (-30.837, 0.5, None),  # 25
        (INF, 0.9, (1.5168, 64.2)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7307797B2/embodiment-6")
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
