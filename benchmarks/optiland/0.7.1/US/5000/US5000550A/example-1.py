"""US5000550A/example-1: zoom lens, 15 elements, 20.6 to 34 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d8, d13, d19, d28
    1: (20.6, 2.8, 17.415, 2.307, 5.9, 39.2801),
    2: (27.2, 2.8, 7.016, 4.747, 3.46, 44.4325),
    3: (34, 2.8, 1.012, 7.187, 1.02, 49.5852),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    1: (0.0, 5.892e-06, -4.947e-10, 3.788e-13, 3.3853e-15),
}


def rows(d8, d13, d19, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (62, 2.2, (1.7725, 49.6)),  # 1
        (20.619, 10.4, None),
        (-394.519, 3.4, (1.61293, 37)),
        (-90.646, 3.6, None),
        (-52.98, 1.6, (1.883, 40.8)),  # 5
        (53.109, 1.94, None),
        (58.07, 3.5, (1.84666, 23.9)),
        (-242.392, d8, None),
        (73.27, 1.2, (1.84666, 23.9)),
        (25.588, 4.65, (1.6516, 58.5)),  # 10
        (-47.628, 0.15, None),
        (26.836, 3.14, (1.6516, 58.5)),
        (130.997, d13, None),
        (INF, 1.5, None),  # 14: stop
        (-60.366, 1.1, (1.816, 46.6)),  # 15
        (51.294, 2.15, None),
        (-37.359, 1.1, (1.6968, 55.5)),
        (27.938, 4.1, (1.80518, 25.4)),
        (-55.566, d19, None),
        (85.181, 3.0, (1.51633, 64.1)),  # 20
        (-110.775, 0.91, None),
        (68.527, 2.0, (1.76182, 26.5)),
        (37.21, 1.93, None),
        (1093.805, 3.8, (1.6968, 55.5)),
        (-37.162, 0.2, None),  # 25
        (464.036, 7.5, (1.6516, 58.5)),
        (-18.493, 1.4, (1.84666, 23.9)),
        (-55.992, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US5000550A/example-1")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
