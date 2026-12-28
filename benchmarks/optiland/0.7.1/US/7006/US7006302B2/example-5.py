"""US7006302B2/example-5: zoom lens, 8 elements, 38.818 to 144.789 mm, f/5.99 to 12.86. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d12, d16
    1: (38.818, 5.99, 28.3, 5.13, 10.28, 8.0),
    2: (75.51, 8.91, 15.48, 12.92, 5.2, 23.65),
    3: (144.789, 12.86, 8.35, 18.3, 1.63, 51.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -9.45451e-05, 2.2776e-06, -1.17696e-08, 1.93175e-09),
    12: (0.0, 2.00136e-05, 2.34827e-06, -1.3289e-07, 4.70455e-09),
    13: (0.0, 1.68265e-05, -4.31675e-06, 5.16556e-08, -1.85108e-10),
    14: (0.0, -1.06547e-04, -4.35529e-06, 4.02358e-08, -2.04606e-10),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-21.913, 1.2, (1.84666, 23.78)),  # 1
        (-29.024, 0.2, None),
        (22.304, 3.49, (1.497, 81.54)),
        (-82.843, d4, None),
        (INF, 1.16, None),  # 5: stop
        (-35.819, 1.1, (1.84666, 23.78)),
        (-205.156, 0.55, None),
        (40.18, 3.48, (1.61293, 37)),
        (-5.998, 1.1, (1.788, 47.37)),
        (33.46, 0.44, None),  # 10
        (26.158, 3.8, (1.58313, 59.38)),
        (-9.658, d12, None),
        (-53.278, 3.3, (1.52542, 55.78)),
        (-82.182, 2.5, None),
        (-11.0, 1.5, (1.7725, 49.6)),  # 15
        (5177.747, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7006302B2/example-5")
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
