"""US11662560B2/example-4: zoom lens, 6 elements, 18.53 to 43.6 mm, f/4.56 to 6.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d9, d11, d13
    1: (18.53, 4.56, 33.79, 32.64, 2.37, 7.98, 29.73),
    2: (26.0, 5.17, 27.72, 18.0, 2.28, 8.08, 36.16),
    3: (43.6, 6.5, 17.4, 2.64, 2.75, 7.61, 48.88),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -4.47785e-06, 4.80655e-08, -5.32262e-10, 1.27701e-12),
    8: (0.0, -3.43112e-05, 3.14927e-08, -2.95172e-09, 4.26192e-11),
    12: (0.0, -3.22505e-05, 1.56251e-07, -1.96015e-08, 3.12929e-10),
}  # fmt: skip


def rows(d6, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, (index, Abbe number)."""
    return [
        (45.893, 1.0, (1.63854, 55.4)),  # 1
        (14.386, 7.03, None),
        (-85.298, 1.7, (1.5311, 55.9)),
        (97.643, 0.4, None),
        (23.337, 2.24, (1.84666, 23.8)),  # 5
        (34.716, d6, None),
        (INF, 1.0, None),  # 7: stop
        (16.308, 2.56, (1.7725, 49.6)),
        (-58.463, d9, None),
        (42172.073, 0.6, (1.8081, 22.8)),  # 10
        (19.038, d11, None),
        (-263.369, 2.08, (1.5311, 55.9)),
        (-27.99, d13, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11662560B2/example-4")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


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
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
