"""US7006302B2/example-8: zoom lens, 9 elements, 39.283 to 144.797 mm, f/6 to 13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d13, d17
    1: (39.283, 6.0, 28.02, 4.38, 10.51, 7.7),
    2: (75.456, 8.8, 15.52, 12.03, 5.26, 22.73),
    3: (144.797, 13.0, 8.36, 17.3, 1.5, 49.86),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 1.56036e-04, 9.55751e-06, 1.90051e-07, -2.51432e-13),
    13: (0.0, 1.73456e-04, 1.05058e-05, -1.61415e-08, 7.62286e-09),
    14: (0.0, -9.31141e-05, -1.96883e-06, 3.73479e-08, -1.41308e-10),
    15: (0.0, -2.24116e-04, -2.79833e-06, 3.35837e-08, -1.77883e-10),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (-22.112, 1.2, (1.84666, 23.78)),  # 1
        (-28.788, 0.2, None),
        (20.896, 3.69, (1.497, 81.54)),
        (-114.716, d4, None),
        (INF, 1.26, None),  # 5: stop
        (-22.657, 1.0, (1.8061, 40.92)),
        (16.08, 1.83, (1.56384, 60.67)),
        (-75.029, 0.3, None),
        (17.476, 4.62, (1.58144, 40.75)),
        (-6.979, 1.3, (1.7725, 49.6)),  # 10
        (-28.094, 0.3, None),
        (-51.912, 2.0, (1.58313, 59.38)),
        (-13.146, d13, None),
        (-126.065, 3.32, (1.52542, 55.78)),
        (-635.196, 2.84, None),  # 15
        (-11.0, 1.5, (1.7725, 49.6)),
        (758.499, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7006302B2/example-8")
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
