"""US7085071B2/data-4: zoom lens, 8 elements, 5.002 to 14.6 mm, f/2.82 to 4.36. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d4, d8, d9, d14, d16
    1: (5.00151, 2.8223, 32.5, 1.49971, 8.70172, 5.99374, 3.35911, 1.30077),
    2: (8.70017, 3.4914, 18.8, 5.85028, 4.34758, 3.54173, 5.92333, 1.18795),
    3: (14.5999, 4.3598, 11.6, 9.30131, 0.90015, 1.00056, 8.63544, 1.01765),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 4.3188e-04, -2.7049e-06, 1.5176e-08),
    3: (0.0, -2.7285e-04, -3.8722e-07, -3.3127e-09),
    5: (0.0, 1.9559e-04, 1.1706e-05, -6.1169e-07),
    6: (0.0, -8.5939e-04, 1.7473e-05, -2.9463e-06),
    10: (0.0, -1.0831e-04, 2.2118e-07, -2.0957e-06),
    11: (0.0, 1.3033e-04, 4.7877e-06, -2.8645e-06),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (-12.015, 11.5002, (1.68893, 31.07)),  # 1
        (INF, 0.15, None),
        (9.6706, 2.8, (1.6935, 53.21)),
        (-1256.8092, d4, None),
        (-13.5835, 0.9, (1.8061, 40.92)),  # 5
        (5.029, 0.7, None),
        (7.9277, 1.8, (1.7847, 26.29)),
        (-49.5064, d8, None),
        (INF, d9, None),  # 9: stop
        (7.7617, 2.5, (1.7432, 49.34)),  # 10
        (-36.1068, 0.15, None),
        (5.361, 1.9996, (1.58913, 61.14)),
        (100.0, 0.7, (1.84666, 23.78)),
        (3.4724, d14, None),
        (7.4451, 2.0, (1.618, 63.33)),  # 15
        (114.2284, d16, None),
        (INF, 1.05, (1.54771, 62.84)),
        (INF, 0.8, None),
        (INF, 0.8, (1.51633, 64.14)),
        (INF, 1.0, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7085071B2/data-4")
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
