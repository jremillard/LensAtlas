"""US9823452B2/example-10: zoom lens, 9 elements, 14.26 to 41.16 mm, f/3.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d4, d6, d12, d17
    1: (14.26, 3.6, 40.275, 7.98, 10.58, 5.9, 1.29),
    2: (24.25, 4.5, None, 6.49, 4.67, 3.48, 10.96),
    3: (41.16, 5.8, None, 5.45, 1.0, 1.5, 26.24),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -3.52816e-05, -6.34338e-08, -2.46277e-09, 1.72457e-11, -1.08367e-13),
    7: (0.0, -5.8101e-05, 3.19578e-08, 0.0, 0.0, 0.0),
    8: (0.225, 6.40243e-05, -3.56726e-08, 0.0, 0.0, 0.0),
    16: (0.0, 5.29931e-05, 6.88364e-07, -2.67817e-08, 3.71008e-10, 0.0),
    17: (0.0, 4.58918e-06, -1.1176e-08, -1.2447e-08, 1.24055e-10, 0.0),
}  # fmt: skip


def rows(d4, d6, d12, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (78.813, 1.8, (1.80139, 45.45)),  # 1
        (13.169, 4.6, None),
        (19.214, 2.8, (1.84666, 23.78)),
        (48.038, d4, None),
        (-17.786, 1.2, (1.91082, 35.25)),  # 5
        (-40.182, d6, None),
        (13.148, 2.8, (1.76802, 49.24)),
        (-34.628, 1.3, None),
        (INF, 3.93, None),  # 9: stop
        (411.39, 1.0, (2.00069, 25.46)),  # 10
        (8.896, 3.76, (1.497, 81.54)),
        (-14.095, d12, None),
        (-39.406, 1.5, (1.68893, 31.16)),
        (44.612, 3.0, (1.95906, 17.47)),
        (-37.129, 3.76, None),  # 15
        (-11.595, 1.5, (1.59282, 68.63)),
        (-47.504, d17, None),
        (INF, 2.5, (1.51633, 64.14)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9823452B2/example-10")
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
