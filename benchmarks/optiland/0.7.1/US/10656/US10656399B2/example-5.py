"""US10656399B2/example-5: zoom lens, 21 elements, 4.85 to 173.42 mm, f/1.66 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d10, d18, d26, d31
    1: (4.85, 1.66, 34.35, 0.6, 42.45, 26.8, 5.63),
    2: (28.43, 2.84, None, 38.06, 12.07, 8.65, 16.7),
    3: (173.42, 4.0, None, 53.86, 1.15, 16.92, 3.56),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 5.94401e-05, -3.08338e-07, 2.85261e-10),
    20: (0.0, -1.84266e-05, -1.20098e-08, 0.0),
    21: (0.0, 3.02711e-05, -9.09733e-09, 0.0),
}  # fmt: skip


def rows(d10, d18, d26, d31):
    """Surfaces 1 to 39: radius, thickness, (index, Abbe number)."""
    return [
        (149.483, 1.46, (1.7725, 49.6)),  # 1
        (64.203, 9.0, (1.43875, 94.93)),
        (-547.013, 0.2, None),
        (1220.09, 1.0, (1.741, 52.64)),
        (70.964, 8.0, (1.43875, 94.93)),  # 5
        (-267.202, 0.1, None),
        (64.797, 6.61, (1.43875, 94.93)),
        (-455.598, 0.1, None),
        (46.412, 5.17, (1.55032, 75.5)),
        (132.392, d10, None),  # 10
        (900.702, 1.1, (1.85135, 40.1)),
        (8.116, 4.62, None),
        (-11.997, 0.52, (1.64, 60.08)),
        (71.545, 0.2, None),
        (30.965, 2.4, (1.92119, 23.96)),  # 15
        (-28.834, 1.02, None),
        (-14.153, 0.5, (1.43875, 94.93)),
        (-32.035, d18, None),
        (INF, 1.1, None),  # 19: stop
        (26.308, 5.0, (1.497, 81.54)),  # 20
        (-25.546, 0.2, None),
        (120.0, 0.7, (1.7725, 49.6)),
        (40.0, 4.2, (1.43875, 94.93)),
        (-24.6, 0.4, None),
        (-41.272, 0.6, (1.72916, 54.68)),  # 25
        (55.656, d26, None),
        (32.169, 3.5, (1.43875, 94.93)),
        (-27.075, 0.1, None),
        (21.518, 3.15, (1.43875, 94.93)),
        (-26.046, 0.6, (1.834, 37.16)),  # 30
        (-230.434, d31, None),
        (27.145, 0.7, (1.816, 46.62)),
        (7.0, 3.39, (1.53172, 48.84)),
        (357.399, 0.8, None),
        (12.107, 0.8, (1.72916, 54.68)),  # 35
        (7.0, 2.5, (1.43875, 94.93)),
        (57.152, 2.17, None),
        (INF, 2.12, (1.51633, 64.14)),
        (INF, 0.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10656399B2/example-5")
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
