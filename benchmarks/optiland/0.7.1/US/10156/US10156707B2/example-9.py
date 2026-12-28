"""US10156707B2/example-9: zoom lens, 8 elements, 4.53 to 34.2 mm, f/3.53 to 6.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d3, d9, d14, d16
    1: (4.53, 3.53, 42.885, 0.4, 10.202, 4.0, 3.707),
    2: (12.5, 5.45, 18.285, 3.999, 3.627, 10.166, 4.782),
    3: (34.2, 6.12, 6.74, 12.537, 0.394, 12.84, 4.53),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 1.47e-05, -1.66e-08, 0.0),
    6: (0.0, -6.77e-04, -9.76e-05, 7.3e-06),
    7: (0.0, -1.29e-03, -6e-05, 5.57e-06),
    11: (0.0, -6.26e-04, 0.0, 0.0),
    12: (0.0, 2.82e-03, 1.41e-05, 0.0),
    14: (0.0, 2.77e-03, 3.27e-04, 9.07e-05),
    15: (0.0, 4.31e-05, 1.21e-05, -2.15e-07),
}  # fmt: skip


def rows(d3, d9, d14, d16):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (15.2088, 0.4, (1.8467, 23.8)),  # 1
        (11.0756, 2.4, (1.6226, 58.19)),
        (-240.5554, d3, None),
        (-88.0063, 0.3, (1.8348, 42.73)),
        (4.5877, 2.0, None),  # 5
        (-100.0, 0.6, (1.5311, 55.9)),
        (9.6801, 0.1, None),
        (8.6174, 1.0, (1.946, 17.98)),
        (21.2278, d9, None),
        (INF, 0.2, None),  # 10: stop
        (3.7223, 2.4, (1.5891, 61.24)),
        (-9.3242, 0.4, None),
        (-90.0, 0.6, (1.6355, 23.89)),
        (5.0319, d14, None),
        (20.0, 1.4, (1.5311, 55.9)),  # 15
        (-45.0, d16, None),
        (INF, 0.5, (1.5168, 63.88)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10156707B2/example-9")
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
