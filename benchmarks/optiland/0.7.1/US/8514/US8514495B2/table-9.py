"""US8514495B2/table-9: zoom lens, 6 elements, 3 to 8.8 mm, f/3.5 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d9, d11, d13
    1: (3.0, 3.5, 42.2, 7.325, 1.994, 1.219, 0.999942),
    2: (5.1, 4.6, 24.3, 3.684, 5.737, 1.117, 0.999985),
    3: (8.8, 5.9, 14.0, 0.319, 1.139, 9.08, 1.000071),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.232e-03, 2.431e-04, -1.565e-05, 4.676e-06),
    4: (0.0, -7.383e-04, -8.727e-05, 1.192e-04, -1.908e-05),
    6: (0.0, -3.563e-03, 0.0, 0.0, 0.0),
    7: (0.0, 1.085e-03, 0.0, 0.0, 0.0),
    10: (0.0, -4.295e-03, 6.693e-04, -1.776e-05, 0.0),
    11: (0.0, -4.405e-03, 4.353e-04, 9.364e-06, 0.0),
    12: (0.0, 5.154e-04, -2.002e-04, 1.794e-05, 0.0),
    13: (0.0, 9.468e-03, -2.045e-03, 3.651e-04, 0.0),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, (index, Abbe number)."""
    return [
        (-34.299, 0.5, (1.6968, 55.5)),  # 1
        (3.1, 0.874, None),
        (8.14, 4.299, (1.63548, 23.9)),
        (36.158, d4, None),
        (INF, 0.0, None),  # 5: stop
        (4.583, 2.165, (1.55332, 71.7)),
        (-5.406, 0.4, None),
        (9.827, 0.722, (1.60641, 27.2)),
        (3.673, d9, None),
        (INF, 0.975, (1.54358, 55.7)),  # 10
        (-14.41, d11, None),
        (15.17, 4.423, (1.68893, 31.2)),
        (11.0, d13, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8514495B2/table-9")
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
