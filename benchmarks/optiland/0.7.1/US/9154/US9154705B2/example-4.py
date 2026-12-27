"""US9154705B2/example-4: zoom lens, 16 elements, 4.76 to 95.45 mm, f/3.47 to 5.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d6, d14, d23, d25, d27
    1: (4.76, 3.47, 41.37, 0.8, 40.21, 5.23, 2.57, 6.9),
    2: (35.0, 5.3, None, 43.31, 12.59, 20.02, 4.3, 4.47),
    3: (262.22, 6.63, None, 68.15, 1.84, 17.04, 16.5, 1.69),
    4: (12.9, 4.09, None, 21.38, 20.58, 12.15, 3.24, 6.35),
    5: (95.45, 5.78, None, 59.26, 8.39, 22.83, 7.67, 1.6),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -9.94201e-06, 2.48173e-07, 0.0),
    16: (0.0, -6.81118e-05, -6.74071e-08, 4.69153e-09),
    17: (0.0, 5.17518e-05, 2.30808e-07, 8.08262e-09),
    26: (0.0, -3.07038e-05, 0.0, 0.0),
    27: (0.0, 7.9492e-05, -2.93829e-07, 0.0),
}  # fmt: skip


def rows(d6, d14, d23, d25, d27):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (120.457, 1.4, (1.83481, 42.73)),  # 1
        (46.107, 0.01, (1.56384, 60.67)),
        (46.107, 6.7, (1.497, 81.54)),
        (-292.51, 0.25, None),
        (43.809, 5.35, (1.497, 81.54)),  # 5
        (364.455, d6, None),
        (126.352, 0.8, (1.883, 40.76)),
        (9.532, 4.43, None),
        (-24.685, 0.8, (1.74156, 49.21)),
        (27.857, 0.82, None),  # 10
        (21.305, 2.71, (1.92286, 18.9)),
        (-104.232, 0.01, (1.56384, 60.67)),
        (-104.232, 0.75, (1.83481, 42.73)),
        (104.232, d14, None),
        (INF, 0.3, None),  # 15: stop
        (10.194, 2.7, (1.58233, 59.3)),
        (-67.288, 1.57, None),
        (13.039, 1.8, (1.51633, 64.14)),
        (65.545, 0.01, (1.56384, 60.67)),
        (65.545, 0.75, (1.90366, 31.32)),  # 20
        (8.184, 1.5, None),
        (13.882, 1.9, (1.497, 81.54)),
        (-36.279, d23, None),
        (-37.684, 0.8, (1.51633, 64.14)),
        (12.0, d25, None),  # 25
        (14.946, 3.08, (1.53071, 55.69)),
        (-17.484, d27, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.53, None),
        (INF, 0.5, (1.51633, 64.14)),  # 30
        (INF, 0.53, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9154705B2/example-4")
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
