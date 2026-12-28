"""US12574644B2/example-4: zoom lens, 16 elements, 21.88 to 67.57 mm, f/4.07 to 4.37. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d3, d11, d14, d23, d27, d31
    1: (21.88, 4.07, 42.49, 0.8, 14.97, 9.82, 2.78, 6.54, 16.86),
    2: (45.59, 4.12, 25.335, 11.17, 4.1, 4.86, 2.62, 9.68, 35.82),
    3: (67.57, 4.37, 17.745, 39.13, 2.01, 3.82, 2.47, 10.19, 44.14),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 2.30674e-08, -1.15961e-07, 3.21262e-10, -1.65906e-12, 5.49493e-15),
    7: (0.0, -1.02455e-05, -1.65284e-07, 8.17057e-10, -6.46084e-12, 2.70015e-14),
    13: (0.0, 2.02843e-06, 6.29417e-08, -4.21795e-10, 3.55461e-12, 0.0),
    14: (0.0, 1.06023e-05, 9.96511e-08, -6.33616e-10, 4.95156e-12, 0.0),
    22: (0.0, -1.77803e-05, 6.36282e-09, 1.01819e-10, -1.94737e-12, 1.03127e-14),
    23: (0.0, 2.92382e-05, -4.05626e-11, -7.36148e-11, -1.25635e-12, 8.53838e-15),
    26: (0.0, 1.45104e-05, -4.43593e-08, -2.87872e-10, 0.0, 0.0),
    27: (0.0, 1.29327e-05, -3.3433e-08, -2.02809e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d11, d14, d23, d27, d31):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (91.216, 1.0, (1.94595, 18)),  # 1
        (76.924, 6.47, (1.59282, 68.6)),
        (1882.947, d3, None),
        (63.113, 1.3, (1.7725, 49.6)),
        (14.995, 9.21, None),  # 5
        (-109.042, 1.0, (1.76802, 49.2)),
        (88.388, 0.2, None),
        (42.934, 4.04, (1.85478, 24.8)),
        (-119.099, 2.21, None),
        (-28.015, 1.16, (1.59282, 68.6)),  # 10
        (-1439.537, d11, None),
        (INF, 1.5, None),  # 12: stop
        (32.879, 3.3, (1.6935, 53.2)),
        (80.385, d14, None),
        (20.962, 0.92, (1.95375, 32.3)),  # 15
        (15.551, 6.2, (1.497, 81.6)),
        (-249.578, 3.0, None),
        (-69.28, 2.72, (1.60342, 38)),
        (-24.735, 0.0, None),
        (-26.323, 1.0, (1.85451, 25.2)),  # 20
        (-73.499, 0.39, None),
        (32.503, 6.12, (1.497, 81.5)),
        (-23.376, d23, None),
        (-40.028, 1.8, (1.94595, 18)),
        (-30.149, 0.84, None),  # 25
        (-43.815, 1.0, (1.76802, 49.2)),
        (52.784, d27, None),
        (63.808, 1.66, (1.59349, 67)),
        (122.711, 6.25, None),
        (-19.51, 1.0, (1.8042, 46.5)),  # 30
        (-27.201, d31, None),
        (INF, 0.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12574644B2/example-4")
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
