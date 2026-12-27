"""US10185131B2/example-8: zoom lens, 8 elements, 12.85 to 49.07 mm, f/3.63 to 6.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d12, d16
    1: (12.85, 3.63, 44.47, 15.59, 5.74, 1.77),
    2: (26.16, 5.0, None, 5.74, 2.59, 14.26),
    3: (49.07, 6.5, None, 0.7, 0.88, 33.17),
}

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, -3.06144e-04, 2.45708e-06),
    4: (0.0, -3.38458e-04, 2.53398e-06),
    7: (0.0, -4.80378e-05, -5.64884e-07),
    8: (0.225, 1.43751e-04, -2.86304e-07),
    12: (0.0, 1.03622e-04, 9.15213e-07),
    14: (0.0, 1.34838e-04, 4.46037e-08),
    15: (0.0, 2.61427e-04, 2.38873e-07),
    16: (0.0, -8.80804e-05, 0.0),
}  # fmt: skip


def rows(d6, d12, d16):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (117.05, 0.9, (1.883, 40.76)),  # 1
        (12.212, 2.4, None),
        (16.695, 0.9, (1.8061, 40.92)),
        (12.542, 0.3, None),
        (13.485, 3.37, (1.84666, 23.78)),  # 5
        (29.029, d6, None),
        (10.343, 3.57, (1.7432, 49.34)),
        (-32.075, 1.0, None),
        (INF, 1.0, None),  # 9: stop
        (-23.131, 0.75, (1.90366, 31.32)),  # 10
        (9.543, 3.44, (1.497, 81.61)),
        (-8.787, d12, None),
        (-18.853, 4.51, (1.63493, 23.9)),
        (-10.0, 2.5, None),
        (-7.428, 1.0, (1.53071, 55.69)),  # 15
        (-779.506, d16, None),
        (INF, 2.6, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10185131B2/example-8")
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
