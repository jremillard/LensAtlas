"""US9134517B2/example-2: zoom lens, 13 elements, 12.61 to 100.94 mm, f/3.9 to 6.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d6, d14, d20, d24
    1: (12.61, 3.9, 45.275, 0.5, 26.61, 3.51, 2.99),
    2: (35.69, 5.76, None, 13.42, 9.97, 7.75, 13.17),
    3: (100.94, 6.6, None, 31.89, 0.5, 11.34, 13.38),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (-0.43, -1.55333e-05, -1.62525e-07, -6.8152e-10),
    10: (0.0, -4.21583e-05, -1.96327e-07, -4.65483e-10),
    15: (-1.196, 2.52448e-05, 1.41837e-07, -7.3913e-10),
    16: (0.0, 7.11443e-05, -1.39829e-07, -4.58246e-10),
    23: (0.0, 2.16824e-06, 3.54736e-07, 2.34083e-09),
}  # fmt: skip


def rows(d6, d14, d20, d24):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (70.0, 2.1, (1.80518, 25.42)),  # 1
        (41.091, 0.2, None),
        (40.884, 5.71, (1.497, 81.61)),
        (376.252, 0.15, None),
        (39.039, 3.69, (1.72916, 54.68)),  # 5
        (121.18, d6, None),
        (106.652, 0.9, (1.91082, 35.25)),
        (10.827, 6.25, None),
        (-25.875, 1.0, (1.88202, 37.22)),
        (-702.716, 0.59, None),  # 10
        (94.327, 2.91, (1.94595, 17.98)),
        (-30.243, 1.46, None),
        (-16.564, 0.9, (1.883, 40.76)),
        (-26.625, d14, None),
        (12.852, 2.85, (1.58313, 59.38)),  # 15
        (-35.669, 2.0, None),
        (INF, 2.0, None),  # 17: stop
        (34.009, 0.9, (1.90366, 31.32)),
        (8.665, 3.35, (1.48749, 70.23)),
        (-18.743, d20, None),  # 20
        (-60.367, 0.9, (1.6968, 55.53)),
        (15.107, 2.27, None),
        (68.537, 1.44, (1.52542, 55.78)),
        (83.721, d24, None),
        (161.561, 4.82, (1.497, 81.61)),  # 25
        (-22.366, 12.84, None),
        (INF, 2.66, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9134517B2/example-2")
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
