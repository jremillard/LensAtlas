"""US9134517B2/example-10: zoom lens, 13 elements, 14.3 to 97.86 mm, f/3.7 to 6.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d13, d19, d23
    1: (14.3, 3.7, 42.04, 0.5, 13.67, 1.98, 2.62),
    2: (37.4, 5.6, None, 11.95, 5.63, 5.08, 12.22),
    3: (97.86, 6.43, None, 28.5, 0.5, 7.23, 14.05),
}

ASPHERES = {  # surface: K, A4, A6
    14: (-0.369, -5.25719e-05, 4.91052e-07),
    15: (0.0, 1.39451e-04, 0.0),
    21: (0.0, -1.57512e-05, 2.21582e-06),
    22: (0.0, 4.71344e-05, -1.58201e-06),
    23: (0.0, 1.44685e-04, -4.1016e-06),
}  # fmt: skip


def rows(d5, d13, d19, d23):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (60.0, 1.1, (2.00069, 25.46)),  # 1
        (36.809, 3.45, (1.72916, 54.68)),
        (144.561, 0.15, None),
        (35.266, 3.4, (1.59522, 67.74)),
        (141.357, d5, None),  # 5
        (78.673, 0.7, (1.883, 40.8)),
        (10.727, 3.41, None),
        (-41.048, 0.7, (1.883, 40.8)),
        (60.729, 0.82, None),
        (22.369, 1.76, (1.94595, 17.98)),  # 10
        (-148.96, 1.32, None),
        (-16.433, 0.7, (1.883, 40.8)),
        (-66.701, d13, None),
        (11.148, 2.83, (1.59201, 67.02)),
        (-25.795, 1.8, None),  # 15
        (INF, 1.2, None),  # 16: stop
        (22.976, 0.7, (1.90366, 31.32)),
        (7.32, 2.87, (1.52249, 59.84)),
        (-16.185, d19, None),
        (88.719, 0.9, (1.52542, 55.78)),  # 20
        (13.985, 1.2, None),
        (-34.42, 1.0, (1.52542, 55.78)),
        (30.026, d23, None),
        (-44.861, 3.39, (1.58267, 46.42)),
        (-16.531, 12.64, None),  # 25
        (INF, 2.66, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9134517B2/example-10")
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
