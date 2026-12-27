"""US9588324B2/example-3: zoom lens, 14 elements, 12.4 to 35.71 mm, f/1.8 to 2.42. Optiland 0.7.1.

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
    1: (12.4, 1.8, 45.89, 0.5, 4.98, 9.0, 3.85, 0.5),
    2: (21.04, 2.2, None, 7.92, 4.02, 4.42, 2.62, 6.79),
    3: (35.71, 2.42, None, 12.94, 3.5, 0.85, 1.18, 17.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 1.43727e-05, -2.40711e-08, -3.26811e-12),
    5: (0.0, -5.05278e-06, 5.19509e-08, 0.0),
    9: (0.0, 1.50774e-05, 8.87157e-08, 0.0),
    11: (0.0, -1.13991e-05, 1.73714e-08, -5.50513e-11),
    12: (0.0, 2.89195e-05, -3.42677e-08, 0.0),
    19: (0.0, 1.2554e-04, 6.48662e-08, 8.52262e-10),
    25: (0.0, -6.78469e-05, 1.24765e-07, 0.0),
}  # fmt: skip


def rows(d3, d8, d10, d19, d25):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (41.45, 1.2, (1.92286, 20.88)),  # 1
        (29.642, 7.0, (1.72916, 54.68)),
        (354.834, d3, None),
        (-765.284, 0.7, (1.85135, 40.1)),
        (12.891, 5.87, None),  # 5
        (-175.111, 0.7, (1.83481, 42.71)),
        (31.739, 2.97, (1.94595, 17.98)),
        (-68.081, d8, None),
        (-16.0, 0.7, (1.85135, 40.1)),
        (-33.17, d10, None),  # 10
        (20.906, 7.0, (1.7432, 49.34)),
        (-31.117, 1.0, None),
        (INF, 1.0, None),  # 13: stop
        (21.835, 6.37, (1.58313, 59.38)),
        (-17.045, 0.7, (1.92286, 20.88)),  # 15
        (105.958, 2.0, None),
        (228.68, 0.7, (1.85135, 40.1)),
        (18.365, 7.0, (1.58313, 59.38)),
        (-17.817, d19, None),
        (-23.878, 2.17, (1.94595, 17.98)),  # 20
        (-17.364, 1.38, None),
        (-44.133, 1.8, (1.63493, 23.89)),
        (-20.479, 1.45, None),
        (-14.131, 0.8, (1.85135, 40.1)),
        (-444.327, d25, None),  # 25
        (INF, 4.0, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9588324B2/example-3")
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
