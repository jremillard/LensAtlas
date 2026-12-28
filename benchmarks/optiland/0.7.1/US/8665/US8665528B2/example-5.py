"""US8665528B2/example-5: zoom lens, 7 elements, 4.12 to 19.4 mm, f/2.88 to 6.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d14, d16
    1: (4.12, 2.88, 39.61, 14.04, 3.84, 2.58, 0.5, 0.518041),
    2: (11.79, 5.14, 18.2, 2.83, 13.84, 1.87, 1.0, 0.527473),
    3: (19.4, 6.08, 11.3, 0.46, 23.84, 1.17, 1.51, 0.541187),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (171.859, -1.64078e-04, 2.06163e-07, 4.27964e-08, -6.21705e-11, -1.14345e-11, 0.0),
    2: (-1.14617, 4.28021e-04, -4.99773e-06, 1.14281e-07, 1.1417e-08, -2.52677e-10, 6.97497e-13),
    5: (-1.12886, 9.44942e-04, -3.83783e-06, 1.38766e-06, 0.0, 0.0, 0.0),
    8: (-14.6489, 1.40536e-03, -5.22821e-05, -4.25627e-05, 0.0, 0.0, 0.0),
    9: (4.23754, -5.39069e-04, 2.65822e-05, -4.24268e-05, -2.01686e-11, 0.0, 0.0),
    11: (-3.80856, 6.85871e-04, -1.6645e-05, 2.03099e-07, 3.89238e-09, 4.75889e-10, 0.0),
    12: (-293.401, 7.21385e-04, -1.02932e-05, -8.49219e-08, 0.0, 9.35952e-10, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (93.993, 0.7, (1.883, 40.8)),  # 1
        (4.791, 1.94, None),
        (8.772, 1.55, (2.14352, 17.8)),
        (14.64, d4, None),
        (4.591, 2.5, (1.85135, 40.1)),  # 5
        (-34.92, 0.5, (1.80518, 25.5)),
        (3.579, 0.63, None),
        (9.086, 1.3, (1.55332, 71.7)),
        (-9.839, 0.46, None),
        (INF, d10, None),  # 10: stop
        (22.267, 1.4, (1.58313, 59.5)),
        (-59.189, d12, None),
        (50.0, 1.0, (1.51633, 64.1)),
        (-50.0, d14, None),
        (INF, 0.5, (1.51633, 64.1)),  # 15
        (INF, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8665528B2/example-5")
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
