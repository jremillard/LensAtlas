"""US9588324B2/example-7: zoom lens, 14 elements, 12.4 to 35.71 mm, f/1.8 to 2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d3, d8, d10, d19, d25
    1: (12.4, 1.8, 45.89, 0.5, 5.49, 9.28, 3.67, 0.5),
    2: (21.65, 2.2, None, 8.07, 4.17, 4.43, 2.34, 7.1),
    3: (35.71, 2.42, None, 11.8, 3.5, 0.85, 0.89, 17.33),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 1.94028e-05, -3.65147e-08, 2.4288e-11),
    5: (0.0, -5.45404e-06, 4.40518e-08, 0.0),
    9: (0.0, 1.36061e-05, 9.16295e-08, 0.0),
    11: (0.0, -1.03446e-05, 2.17942e-08, -3.82013e-11),
    12: (0.0, 2.94461e-05, -2.63599e-08, 0.0),
    19: (0.0, 1.2953e-04, 4.40349e-08, 1.17715e-09),
    25: (0.0, -6.86053e-05, 1.48065e-07, 0.0),
}  # fmt: skip


def rows(d3, d8, d10, d19, d25):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (38.579, 1.2, (1.92286, 20.88)),  # 1
        (28.391, 6.77, (1.72916, 54.68)),
        (260.742, d3, None),
        (-254.753, 0.7, (1.85135, 40.1)),
        (13.117, 5.89, None),  # 5
        (173.291, 3.2, (1.94595, 17.98)),
        (-27.008, 0.7, (1.83481, 42.71)),
        (-185.4, d8, None),
        (-16.0, 0.7, (1.85135, 40.1)),
        (-33.17, d10, None),  # 10
        (20.732, 7.0, (1.7432, 49.34)),
        (-31.687, 1.0, None),
        (INF, 1.0, None),  # 13: stop
        (22.248, 6.39, (1.58313, 59.38)),
        (-16.656, 0.7, (1.92286, 20.88)),  # 15
        (177.449, 2.0, None),
        (-9100.541, 0.7, (1.85135, 40.1)),
        (18.293, 7.0, (1.58313, 59.38)),
        (-17.226, d19, None),
        (-23.885, 2.38, (1.94595, 17.98)),  # 20
        (-17.364, 1.39, None),
        (-42.826, 1.8, (1.63493, 23.89)),
        (-21.908, 1.46, None),
        (-14.714, 0.8, (1.85135, 40.1)),
        (-240.607, d25, None),  # 25
        (INF, 4.0, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9588324B2/example-7")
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
