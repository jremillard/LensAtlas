"""US9602733B2/example-10: zoom lens, 7 elements, 14.35 to 40.95 mm, f/3.64 to 5.82. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (14.35, 3.64, 41.63, 19.73, 3.01, 3.97),
    2: (24.24, 4.45, None, 7.05, 8.53, 5.51),
    3: (40.95, 5.82, None, 0.6, 13.8, 14.31),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 2.72241e-05, -5.99429e-08, 1.91612e-11),
    2: (0.0, 2.14057e-06, 1.97234e-07, -1.42016e-09),
    5: (0.0, 4.22435e-05, 5.32305e-08, 6.25519e-08),
    8: (0.0, -2.99726e-04, -2.22853e-06, -2.47487e-07),
    12: (0.0, 8.99368e-05, -6.95079e-07, 0.0),
    14: (0.0, -1.81614e-07, -3.28774e-08, 1.79232e-10),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-168.268, 0.8, (1.854, 40.39)),  # 1
        (15.084, 3.5, None),
        (21.978, 1.5, (1.94595, 17.98)),
        (37.039, d4, None),
        (8.851, 2.27, (1.76802, 49.24)),  # 5
        (16.925, 2.0, None),
        (INF, 1.06, None),  # 7: stop
        (25.356, 3.0, (1.7432, 49.34)),
        (-7.627, 0.6, (1.8, 29.84)),
        (89.056, d10, None),  # 10
        (199.095, 0.4, (1.58313, 59.38)),
        (18.947, d12, None),
        (-115.357, 3.3, (1.76802, 49.24)),
        (-22.102, 12.0, None),
        (INF, 3.0, (1.51633, 64.14)),  # 15
        (INF, 0.65, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9602733B2/example-10")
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
