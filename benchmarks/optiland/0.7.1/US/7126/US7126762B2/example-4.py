"""US7126762B2/example-4: zoom lens, 8 elements, 6.34 to 36.82 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, d3, d9, d14, d16, d18; F/4 is assumed, no result depends on it
    1: (6.34, 4.0, 0.7, 19.585, 3.996, 6.817, 1.115216),
    2: (15.5, 4.0, 10.671, 7.511, 8.293, 7.479, 1.124847),
    3: (36.82, 4.0, 16.178, 1.3, 22.12, 4.348, 1.158305),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -6.07977e-04, 2.25294e-05, -4.18253e-07, 3.40728e-09),
    7: (0.0, -7.82394e-04, 2.50059e-05, -5.2051e-07, 4.17755e-09),
    11: (0.0, -7.40167e-04, -2.50692e-05, -5.46704e-07, -5.52918e-08),
}  # fmt: skip


def rows(d3, d9, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (25.16, 0.8, (1.84666, 23.78)),  # 1
        (18.4, 2.7, (1.7725, 49.65)),
        (140.1, d3, None),
        (40.693, 1.0, (1.834, 37.35)),
        (8.018, 3.25, None),  # 5
        (-65.381, 1.2, (1.60602, 57.44)),
        (8.532, 0.8, None),
        (11.854, 2.0, (1.80518, 25.46)),
        (-1327.469, d9, None),  # 9: stop
        (INF, 0.9, None),  # 10
        (4.669, 2.035, (1.66547, 55.18)),
        (486.933, 0.2, None),
        (7.866, 0.6, (1.84666, 23.78)),
        (3.673, d14, None),
        (12.91, 1.935, (1.7433, 49.23)),  # 15
        (134.32, d16, None),
        (INF, 0.9, (1.5168, 64.2)),
        (INF, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7126762B2/example-4")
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
