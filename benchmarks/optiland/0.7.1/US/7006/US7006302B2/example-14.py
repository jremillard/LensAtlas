"""US7006302B2/example-14: zoom lens, 7 elements, 7.959 to 23.85 mm, f/3.19 to 4.35. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14
    1: (7.959, 3.19, 30.0, 19.64, 1.43, 5.56),
    2: (15.018, 3.55, 16.64, 7.54, 9.56, 4.0),
    3: (23.85, 4.35, 10.63, 2.2, 17.93, 2.75),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-13.972, -7.21162e-05, -4.84391e-06, 1.75836e-07, 1.94666e-09),
    4: (1884.188, -2.7529e-04, -7.9031e-06, 3.09273e-07, -5.54978e-11),
    6: (0.014, 1.17229e-04, -9.88926e-06, 0.0, 0.0),
    7: (0.0, 3.03311e-04, -1.40106e-05, 8.25907e-08, 0.0),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (82.606, 1.2, (1.60762, 63.76)),  # 1
        (7.9, 3.34, None),
        (30.296, 2.4, (1.58423, 30.49)),
        (273.072, d4, None),
        (INF, 0.8, None),  # 5: stop
        (9.472, 2.0, (1.75881, 50.65)),
        (300.944, 0.1, None),
        (14.801, 2.4, (1.788, 47.4)),
        (-22.681, 2.88, (1.7114, 28.95)),
        (4.827, 1.3, None),  # 10
        (10.058, 1.5, (1.729, 54.8)),
        (18.866, d12, None),
        (-114.527, 2.0, (1.74637, 52.26)),
        (-18.783, d14, None),
        (INF, 0.96, (1.54771, 62.84)),  # 15
        (INF, 0.6, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.48, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7006302B2/example-14")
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
