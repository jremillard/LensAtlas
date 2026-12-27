"""US9588324B2/example-9: zoom lens, 12 elements, 12.2 to 35.14 mm, f/1.8 to 2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d2, d7, d9, d18, d22
    1: (12.2, 1.8, 40.0, 0.5, 6.68, 8.36, 6.81, 0.5),
    2: (20.7, 2.2, None, 10.19, 4.48, 4.46, 4.68, 7.77),
    3: (35.14, 2.42, None, 15.03, 3.5, 0.85, 2.23, 20.38),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 7.07752e-06, -1.37255e-08, -1.48761e-11),
    4: (0.0, 1.81161e-06, 7.45026e-08, 0.0),
    8: (0.0, 1.87518e-05, 9.16393e-08, 0.0),
    11: (0.0, -5.56716e-06, 2.79877e-08, -4.45588e-11),
    12: (0.0, 2.98246e-05, -1.94313e-08, 0.0),
    18: (0.0, 8.01803e-05, 1.45857e-07, 9.9859e-10),
    22: (0.0, -4.46427e-05, -2.33168e-08, 0.0),
}  # fmt: skip


def rows(d2, d7, d9, d18, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (35.584, 5.45, (1.497, 81.61)),  # 1
        (337.853, d2, None),
        (95.496, 0.7, (1.85135, 40.1)),
        (12.588, 7.63, None),
        (-34.254, 0.7, (1.83481, 42.71)),  # 5
        (-972.836, 2.29, (1.94595, 17.98)),
        (-32.533, d7, None),
        (-16.0, 0.7, (1.85135, 40.1)),
        (-33.171, d9, None),
        (INF, 1.2, None),  # 10: stop
        (21.932, 6.55, (1.7432, 49.34)),
        (-31.482, 0.5, None),
        (16.592, 7.0, (1.497, 81.61)),
        (-21.663, 0.7, (1.84666, 23.78)),
        (86.054, 2.0, None),  # 15
        (-4928.515, 0.7, (1.85135, 40.1)),
        (11.226, 7.0, (1.58313, 59.38)),
        (-20.445, d18, None),
        (-43.014, 3.25, (1.92286, 20.88)),
        (-17.608, 1.85, None),  # 20
        (-13.818, 0.8, (1.85135, 40.1)),
        (-56.995, d22, None),
        (INF, 4.0, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9588324B2/example-9")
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
