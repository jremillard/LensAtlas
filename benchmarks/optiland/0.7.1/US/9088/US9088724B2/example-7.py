"""US9088724B2/example-7: zoom lens, 12 elements, 4.55 to 113.65 mm, f/3.25 to 7.15. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d12, d20, d22, d24
    1: (4.55, 3.25, 40.565, 0.45, 20.77, 2.15, 3.0, 4.51),
    2: (21.72, 5.46, None, 13.14, 6.87, 6.4, 8.32, 4.92),
    3: (113.65, 7.15, None, 27.39, 0.1, 8.53, 10.52, 1.1),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -2.33331e-05, -8.82086e-08, -3.7985e-10),
    4: (0.0, 5.65699e-06, -3.83298e-08, 0.0),
    7: (0.0, 3.44232e-04, 1.57622e-06, 1.91155e-07),
    14: (0.0, -2.33678e-04, 1.0943e-06, -7.33405e-09),
    15: (0.0, 2.47542e-04, -2.25993e-07, 0.0),
    23: (0.0, -1.94039e-04, -6.12963e-06, 0.0),
    24: (-2.234, -5.41577e-04, -2.49015e-06, -1.59781e-07),
}  # fmt: skip


def rows(d4, d12, d20, d22, d24):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (50.628, 0.7, (1.91082, 35.25)),  # 1
        (21.986, 0.1, None),
        (15.69, 4.1, (1.55087, 71.79)),
        (-41.939, d4, None),
        (-32.01, 0.39, (1.883, 40.76)),  # 5
        (6.924, 1.53, None),
        (36.748, 0.4, (1.7432, 49.29)),
        (12.347, 0.1, None),
        (11.062, 1.95, (1.94595, 17.98)),
        (-4083.155, 0.5, None),  # 10
        (-21.333, 0.41, (1.83481, 42.71)),
        (191.16, d12, None),
        (INF, 0.2, None),  # 13: stop
        (6.121, 2.06, (1.6779, 54.89)),
        (-26.116, 0.04, None),  # 15
        (9.978, 1.69, (1.52249, 59.84)),
        (-8.574, 0.38, (1.91082, 35.25)),
        (5.449, 0.27, None),
        (7.954, 1.56, (1.5311, 55.91)),
        (-10.22, d20, None),  # 20
        (98.285, 0.36, (1.5311, 55.91)),
        (4.892, d22, None),
        (-544.817, 2.45, (1.5311, 55.91)),
        (-6.977, d24, None),
        (INF, 0.3, (1.51633, 64.14)),  # 25
        (INF, 0.4, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.53, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9088724B2/example-7")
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
