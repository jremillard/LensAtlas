"""US10185131B2/example-14: zoom lens, 9 elements, 9.6 to 18.43 mm, f/3.63 to 5.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17
    1: (9.6, 3.63, 53.39, 22.18, 3.88, 5.0),
    2: (13.58, 4.6, None, 12.33, 3.77, 8.17),
    3: (18.43, 5.78, None, 6.53, 3.34, 12.61),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 6.85747e-06, -1.02676e-07, 5.72335e-10, 0.0),
    4: (0.0, -2.74806e-05, -2.27684e-07, 0.0, 0.0),
    8: (0.0, -7.8237e-05, -3.93359e-07, 0.0, 0.0),
    9: (0.0, 5.84011e-05, 5.78357e-07, 0.0, 0.0),
    13: (0.0, -8.31381e-05, -1.97851e-06, 1.5483e-08, -2.3742e-09),
    17: (0.0, 1.62502e-04, -6.60527e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (23.362, 0.51, (1.94595, 17.98)),  # 1
        (11.523, 6.93, None),
        (-311.41, 0.5, (1.8061, 40.92)),
        (14.616, 2.63, None),
        (20.325, 4.0, (1.94595, 17.98)),  # 5
        (229.857, d6, None),
        (INF, 1.2, None),  # 7: stop
        (8.1, 2.33, (1.497, 81.61)),
        (-783.952, 3.82, None),
        (26.179, 1.95, (1.497, 81.61)),  # 10
        (-20.083, 0.5, (2.00069, 25.46)),
        (206.331, 1.0, None),
        (43.679, 4.31, (1.58313, 59.38)),
        (-5.929, 0.5, (1.8061, 40.92)),
        (-17.567, d15, None),  # 15
        (-8.2, 0.5, (1.497, 81.61)),
        (-32.744, d17, None),
        (INF, 2.6, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10185131B2/example-14")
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
