"""US7443605B2/example-2: zoom lens, 8 elements, 5.8 to 31.01 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, d2, d8, d14, d16, d18; F/4 is assumed, no result depends on it
    1: (5.8, 4.0, 0.8, 25.106, 5.468, 3.754, 1.103299),
    2: (13.41, 4.0, 8.952, 9.465, 9.582, 5.753, 1.097554),
    3: (31.01, 4.0, 16.78, 1.4, 21.976, 7.115, 1.103721),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -3.18173e-04, 9.58115e-06, -1.23182e-07, 4.24893e-10),
    6: (0.0, -3.88362e-04, 1.16588e-05, -1.78053e-07, 8.8533e-10),
    12: (0.0, -5.12135e-04, -1.12598e-05, -4.40495e-07, 2.26134e-08),
    15: (0.0, -3.11346e-05, 1.56086e-06, -5.83724e-08, 7.40097e-10),
}  # fmt: skip


def rows(d2, d8, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (34.278, 3.0, (1.72916, 54.68)),  # 1
        (754.291, d2, None),
        (46.805, 1.0, (1.8061, 33.27)),
        (8.118, 4.5, None),
        (-55.046, 0.8, (1.665564, 54.76)),  # 5
        (13.508, 0.711, None),
        (15.356, 2.3, (1.846664, 23.78)),
        (402.328, d8, None),  # 8: stop
        (INF, 0.9, None),
        (7.736, 1.8, (1.72916, 54.68)),  # 10
        (386.549, 1.646, None),
        (11.044, 1.9, (1.665564, 54.76)),
        (-165.351, 0.7, (1.846664, 23.78)),
        (6.144, d14, None),
        (14.506, 2.15, (1.804313, 40.87)),  # 15
        (-685.647, d16, None),
        (INF, 2.1, (1.516798, 64.2)),
        (INF, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7443605B2/example-2")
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
