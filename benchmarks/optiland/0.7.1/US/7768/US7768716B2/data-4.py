"""US7768716B2/data-4: zoom lens, 4 elements, 3.8 to 10.6 mm, f/2.8 to 5.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3

POSITIONS = {  # focal length, F-number, half field, d2, d7
    1: (3.8, 2.8, 31.8, 5.88, 0.56),
    2: (5.0, 3.3, 24.1, 4.15, 1.6),
    3: (10.6, 5.4, 12.2, 1.21, 6.51),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.7471, -1.4226e-03, 6.5133e-04, -4.6454e-05, 8.7004e-07),
    2: (-8.0216, -3.3136e-03, 1.2213e-03, -8.1474e-05, 3.7344e-07),
    4: (0.4278, -1.3528e-02, -1.1334e-03, -1.6795e-03, -1.0532e-03),
    5: (-0.3099, 1.7843e-02, 6.9048e-04, -9.8864e-03, 2.6979e-03),
    6: (0.0, -3.6225e-02, 1.1625e-02, -1.6419e-02, 5.0282e-03),
    7: (-0.6338, -4.2511e-02, 2.554e-02, -4.8808e-03, 1.7965e-04),
    8: (0.0, 1.1036e-02, -1.7247e-03, -1.9329e-05, 1.4789e-05),
    9: (-6.0409, 6.0114e-03, -1.7213e-03, -4.3832e-07, 1.2409e-05),
}  # fmt: skip


def rows(d2, d7):
    """Surfaces 1 to 11: radius, thickness, (index, Abbe number)."""
    return [
        (-7.951, 0.5, (1.497, 81.54)),  # 1
        (9.24, d2, None),
        (INF, 0.3, None),  # 3: stop
        (2.042, 1.32, (1.52542, 55.78)),
        (-3.427, 0.23, None),  # 5
        (-97.277, 1.08, (1.60687, 27.03)),
        (1.561, d7, None),
        (-65.86, 1.07, (1.52542, 55.78)),
        (-4.157, 2.05, None),
        (INF, 0.5, (1.51633, 64.14)),  # 10
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7768716B2/data-4")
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
