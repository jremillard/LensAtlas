"""US8243371B2/table-1: zoom lens, 11 elements, 5 to 73.01 mm, f/3.3 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d18, d22, d26
    1: (5.0, 3.3, 41.7, 0.535, 14.878, 2.529, 4.775, 0.594326),
    2: (18.0, 5.1, 12.1, 13.381, 6.389, 9.724, 7.046, 0.59909),
    3: (73.01, 6.0, 3.0, 26.958, 1.4, 16.189, 2.3, 0.599334),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -6.065e-04, -2.753e-05, -5.901e-08, 0.0),
    12: (0.0, -3.782e-04, -2.572e-05, 1.966e-07, 0.0),
    14: (-1.0, -8.997e-06, 5.688e-05, -6.206e-06, 0.0),
    15: (0.0, 2.937e-04, 7.356e-05, -9.332e-06, 0.0),
    19: (0.0, 7.061e-04, -4.537e-05, 1.318e-06, 0.0),
    20: (0.0, 1.846e-03, -2.539e-05, -1.967e-06, 3.466e-08),
    21: (0.0, 1.2e-03, 7.061e-06, -1.84e-06, 0.0),
}  # fmt: skip


def rows(d6, d12, d18, d22, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (30.448, 1.0, (1.90366, 31.3)),  # 1
        (18.804, 0.17, None),
        (18.873, 3.131, (1.59282, 68.6)),
        (65.68, 0.1, None),
        (28.739, 2.406, (1.59282, 68.6)),  # 5
        (399.6, d6, None),
        (52.632, 0.7, (1.83481, 42.7)),
        (6.772, 2.343, None),
        (-22.79, 0.7, (1.7725, 49.6)),
        (10.291, 0.1, None),  # 10
        (7.494, 1.4, (2.00178, 19.3)),
        (17.158, d12, None),
        (INF, 0.6, None),  # 13: stop
        (4.893, 1.42, (1.55332, 71.7)),
        (-15.359, 0.1, None),  # 15
        (5.483, 1.2, (1.497, 81.6)),
        (8.348, 0.7, (1.90366, 31.3)),
        (3.358, d18, None),
        (30.823, 2.333, (1.54358, 55.7)),
        (-7.032, 0.1, None),  # 20
        (-7.115, 0.7, (1.60641, 27.2)),
        (-15.392, d22, None),
        (INF, 0.35, (1.5168, 64.2)),
        (INF, 0.51, None),
        (INF, 0.5, (1.5168, 64.2)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8243371B2/table-1")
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
