"""US8587876B2/example-1: zoom lens, 7 elements, 5.1 to 19.16 mm, f/3.51 to 6.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14
    1: (5.1, 3.51, 39.375, 11.09, 1.22, 3.49),
    2: (8.91, 5.45, None, 6.77, 11.03, 1.85),
    3: (19.16, 6.96, None, 0.4, 24.87, 0.51),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 2.08019e-03, -3.26772e-05, 3.75554e-07),
    2: (3.328, 6.5891e-04, 1.8888e-05, -7.45717e-07),
    5: (0.0, -6.95567e-04, 3.7413e-05, 1.19289e-07),
    6: (0.0, -5.64334e-04, 2.76133e-05, 3.58379e-07),
    8: (0.0, -3.97291e-04, 9.65125e-07, 0.0),
    9: (0.0, 4.5818e-04, 0.0, 0.0),
    14: (0.0, 4.52981e-04, 2.255e-09, 0.0),
    15: (0.0, -9.1914e-04, 1.88942e-05, 0.0),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (-7.487, 0.97, (1.5311, 55.91)),  # 1
        (12.191, 1.79, None),
        (INF, 7.0, (1.883, 40.8)),
        (INF, 0.3, None),
        (30.132, 1.5, (1.63493, 23.9)),  # 5
        (-70.0, d6, None),
        (INF, 0.7, None),  # 7: stop
        (6.129, 2.38, (1.497, 81.54)),
        (-16.278, 0.11, None),
        (11.001, 3.49, (1.76182, 26.52)),  # 10
        (-12.852, 0.4, (1.84666, 23.78)),
        (4.54, d12, None),
        (14.287, 2.9, (1.5311, 55.91)),
        (-9.746, d14, None),
        (-20.0, 0.61, (1.5311, 55.91)),  # 15
        (-20.0, 0.35, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8587876B2/example-1")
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
