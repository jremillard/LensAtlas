"""US9602733B2/example-13: zoom lens, 9 elements, 14.35 to 40.95 mm, f/3.64 to 5.83. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d6, d13, d15
    1: (14.35, 3.64, 41.635, 17.37, 4.5, 4.0),
    2: (24.24, 4.45, None, 6.14, 9.23, 5.5),
    3: (40.95, 5.83, None, 0.6, 13.08, 14.18),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 1.07603e-05, 8.22641e-07, -3.03419e-09),
    4: (0.0, 3.78781e-05, 9.17467e-07, -1.04299e-09),
    7: (0.0, -6.25297e-05, -3.77391e-07, -1.26726e-08),
    13: (0.0, 1.31616e-04, 1.24879e-06, 3.14782e-08),
    15: (0.0, 7.80282e-05, -1.17984e-06, 0.0),
    17: (0.0, -1.75007e-06, 5.75761e-09, -3.96356e-11),
}  # fmt: skip


def rows(d6, d13, d15):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (33.889, 0.8, (1.883, 40.76)),  # 1
        (13.101, 3.5, None),
        (-76.255, 0.5, (1.854, 40.39)),
        (37.934, 0.2, None),
        (15.214, 1.5, (1.94595, 17.98)),  # 5
        (26.122, d6, None),
        (8.154, 2.4, (1.76802, 49.24)),
        (11.279, 0.6, (1.8081, 22.76)),
        (8.606, 2.0, None),
        (INF, 1.0, None),  # 10: stop
        (14.609, 0.4, (1.8081, 22.76)),
        (8.383, 2.7, (1.76802, 49.24)),
        (-69.528, d13, None),
        (36.433, 0.4, (1.58313, 59.38)),
        (12.312, d15, None),  # 15
        (-25.221, 2.8, (1.76802, 49.24)),
        (-16.102, 12.0, None),
        (INF, 3.0, (1.51633, 64.14)),
        (INF, 0.65, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9602733B2/example-13")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
