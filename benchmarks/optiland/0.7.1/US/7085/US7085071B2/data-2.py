"""US7085071B2/data-2: zoom lens, 9 elements, 5.001 to 14.6 mm, f/2.83 to 3.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d4, d8, d9, d14, d15, d18
    1: (5.00105, 2.8257, 32.6, 0.99857, 7.15056, 5.89443, 0.09997, 1.09996, 3.44559),
    2: (8.70106, 3.6392, 19.4, 3.65006, 4.49602, 2.01648, 3.14699, 2.13853, 3.23816),
    3: (14.59966, 3.9902, 11.6, 6.94968, 1.19946, 0.9996, 4.80819, 3.23284, 1.49935),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 3.6062e-04, -2.8033e-06, 1.5008e-08),
    3: (0.0, -3.7455e-04, -7.5607e-07, -3.3775e-08),
    5: (0.0, 6.1124e-04, 8.96e-06, -1.0452e-06),
    6: (0.0, -1.6183e-03, 4.0365e-05, -9.1482e-06),
    10: (0.0, -4.5256e-04, -1.2357e-05, -9.2827e-07),
}  # fmt: skip


def rows(d4, d8, d9, d14, d15, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (-13.7597, 11.4997, (1.68893, 31.07)),  # 1
        (INF, 0.15, None),
        (8.2086, 3.3, (1.618, 63.33)),
        (-49.7588, d4, None),
        (-11.368, 0.9, (1.7432, 49.34)),  # 5
        (4.3173, 1.5983, None),
        (10.2292, 1.3, (1.71736, 29.52)),
        (-32.6994, d8, None),
        (INF, d9, None),  # 9: stop
        (4.7862, 3.1647, (1.7432, 49.34)),  # 10
        (20.0, 0.7, (1.84666, 23.78)),
        (4.1429, 1.0, None),
        (56.6663, 1.4, (1.6935, 53.21)),
        (-12.7945, d14, None),
        (INF, d15, None),  # 15
        (7.8917, 3.0, (1.60311, 60.64)),
        (-20.0, 0.7, (1.84666, 23.78)),
        (304.7498, d18, None),
        (INF, 1.05, (1.54771, 62.84)),
        (INF, 0.8, None),  # 20
        (INF, 0.8, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7085071B2/data-2")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
