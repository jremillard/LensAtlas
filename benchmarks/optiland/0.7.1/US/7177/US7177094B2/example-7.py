"""US7177094B2/example-7: zoom lens, 9 elements, 6.006 to 14.497 mm, f/2.82 to 4.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d8, d14, d16
    1: (6.00574, 2.8248, 32.7, 13.57761, 1.39965, 7.23336),
    2: (9.32712, 3.531, 21.5, 7.20846, 9.6381, 5.38063),
    3: (14.49692, 4.2987, 13.9, 1.49942, 5.8179, 14.89331),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -1.4911e-05, -1.165e-06, 4.2491e-09),
    10: (0.0, -2.3339e-04, -2.6427e-06, -2.6924e-07),
    19: (0.0, 1.809e-04, 4.123e-06, -1.2807e-07),
}  # fmt: skip


def rows(d8, d14, d16):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (21.2933, 1.2, (1.7859, 44.2)),  # 1
        (9.1188, 2.9, None),
        (INF, 12.5, (1.7859, 44.2)),
        (INF, 0.3, None),
        (580.7411, 0.9, (1.58267, 46.42)),  # 5
        (7.7517, 0.44, None),
        (8.2515, 1.9, (1.84666, 23.78)),
        (15.6144, d8, None),
        (INF, 1.0, None),  # 9: stop
        (5.7808, 2.5, (1.7432, 49.34)),  # 10
        (13.0, 0.7, (1.84666, 23.78)),
        (5.2982, 0.8, None),
        (14.1056, 1.5, (1.72916, 54.68)),
        (-27.2119, d14, None),
        (13.789, 1.4, (1.48749, 70.23)),  # 15
        (20.8162, d16, None),
        (100.9793, 0.8, (1.84666, 23.78)),
        (13.5, 2.1, (1.8061, 40.92)),
        (-25.2224, 0.66, None),
        (INF, 1.44, (1.54771, 62.84)),  # 20
        (INF, 0.8, None),
        (INF, 0.6, (1.51633, 64.14)),
        (INF, 1.3601, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7177094B2/example-7")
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
