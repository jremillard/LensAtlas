"""US8786956B2/example-5: zoom lens, 10 elements, 9.225 to 17.55 mm, f/3.6 to 4.59. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d16, d18, d22
    1: (9.225, 3.6, 49.536, 18.899, 1.6, 3.5, 2.001437),
    2: (12.728, 3.991, None, 9.079, 3.94, 6.172, 2.002186),
    3: (17.55, 4.586, None, 2.31, 6.44, 10.858, 2.00427),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 9.7827e-05, -3.96739e-07, 1.0401e-09, -2.44027e-12, 4.51134e-15, -4.80714e-18),
    2: (0.0, 8.00729e-05, 7.40588e-08, -2.99427e-09, -6.22485e-12, 1.34619e-14, 1.07821e-16),
    15: (0.0, -1.94917e-04, -5.69038e-07, 4.41353e-09, -5.11978e-10, 9.10268e-12, 0.0),
}  # fmt: skip


def rows(d6, d16, d18, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (216.715, 2.6, (1.8086, 40.41)),  # 1
        (20.136, 7.623, None),
        (-37.237, 1.447, (1.6968, 55.48)),
        (13.12, 3.785, None),
        (23.177, 5.99, (1.90366, 31.31)),  # 5
        (270.876, d6, None),
        (INF, 4.043, None),  # 7: stop
        (13.034, 3.998, (1.51823, 58.96)),
        (-51.553, 4.691, None),
        (-15.489, 1.4, (1.91082, 35.25)),  # 10
        (-103.074, 0.3, None),
        (12.464, 0.7, (1.83481, 42.72)),
        (8.887, 4.768, (1.497, 81.61)),
        (-18.089, 0.3, None),
        (112.624, 1.5, (1.58313, 59.38)),  # 15
        (INF, d16, None),
        (108.106, 0.8, (1.83481, 42.72)),
        (20.891, d18, None),
        (40.627, 3.541, (1.497, 81.61)),
        (-53.205, 12.0, None),  # 20
        (INF, 3.0, (1.5168, 64.2)),
        (INF, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8786956B2/example-5")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
