"""US9507169B2/example-7: zoom lens, 13 elements, 72.14 to 203.68 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d10, d18, d20, d24
    1: (72.14, 4.12, 1.5, 22.067, 12.61, 15.515, 18.126),
    2: (120.11, 4.12, 58.779, 19.437, 6.344, 21.781, 13.406),
    3: (203.68, 4.12, 76.541, 1.5, 2.495, 25.63, 18.706),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, -1.2265e-05, -1.4384e-08, -2.0345e-11, 1.254e-13),
    18: (0.0, 7.1272e-06, -2.6106e-08, 7.0501e-11, -2.2784e-13),
}  # fmt: skip


def rows(d5, d10, d18, d20, d24):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (121.51, 3.402, (1.7725, 49.62)),  # 1
        (471.503, 0.2, None),
        (138.72, 1.5, (1.6727, 32.17)),
        (62.298, 6.028, (1.497, 81.61)),
        (1557.77, d5, None),  # 5
        (717.948, 1.0, (1.9108, 35.25)),
        (18.413, 4.239, (1.9212, 23.96)),
        (82.689, 1.72, None),
        (-64.356, 1.0, (1.834, 37.35)),
        (284.447, d10, None),  # 10
        (29.555, 3.776, (1.834, 37.35)),
        (281.869, 1.743, None),
        (INF, 1.0, None),  # 13: stop
        (32.617, 4.383, (1.5168, 64.2)),
        (-52.916, 1.0, (1.9037, 31.31)),  # 15
        (25.397, 2.156, None),
        (26.659, 4.98, (1.4971, 81.56)),
        (-36.927, d18, None),
        (195.033, 1.0, (1.497, 81.61)),
        (29.174, d20, None),  # 20
        (-81.984, 2.732, (1.8467, 23.78)),
        (-38.884, 14.268, None),
        (-26.41, 1.0, (1.4875, 70.44)),
        (-964.49, d24, None),
        (INF, 2.0, (1.5168, 64.2)),  # 25
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9507169B2/example-7")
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
