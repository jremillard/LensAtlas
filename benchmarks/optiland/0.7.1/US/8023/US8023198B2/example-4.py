"""US8023198B2/example-4: zoom lens, 7 elements, 6.87 to 25.9 mm, f/3.01 to 6.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d13, d15
    1: (6.87, 3.01, 12.93, 4.38, 2.72),
    2: (13.34, 4.36, 4.83, 10.4, 2.33),
    3: (25.9, 6.97, 0.65, 21.3, 1.62),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.337, -1.0427e-03, 4.0949e-05, -1.2169e-06, 9.3754e-08),
    4: (-0.269, -1.3117e-03, 6.683e-05, -3.615e-06, 1.7574e-07),
    8: (-0.877, -2.4656e-04, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d13, d15):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (78.8098, 0.8, (1.883, 40.77)),  # 1
        (6.3574, 0.7, None),
        (7.8612, 0.9, (1.5327, 56.19)),
        (7.1139, 0.7, None),
        (9.2797, 1.6, (1.84666, 23.78)),  # 5
        (25.4891, d6, None),
        (INF, 0.0, None),  # 7: stop
        (5.6968, 1.7, (1.58313, 59.38)),
        (-15.8471, 0.1, None),
        (6.1788, 1.7, (1.7725, 49.61)),  # 10
        (-13.669, 0.6, (1.85026, 32.35)),
        (3.3628, 0.6, None),
        (INF, d13, None),
        (46.2953, 1.9, (1.5327, 56.19)),
        (-14.5407, d15, None),  # 15
        (INF, 0.3, (1.54437, 70.51)),
        (INF, 0.4, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8023198B2/example-4")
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
