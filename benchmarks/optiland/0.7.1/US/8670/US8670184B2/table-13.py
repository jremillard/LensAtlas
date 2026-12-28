"""US8670184B2/table-13: zoom lens, 5 elements, 4.7 to 27.2 mm, f/3.6 to 6.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d9, d11, d15
    1: (4.7, 3.6, 39.6, 19.413, 3.063, 3.894, 0.5894),
    2: (11.99, 5.8, 18.0, 5.425, 11.621, 3.771, 0.584163),
    3: (27.2, 6.6, 8.6, 0.67, 28.999, 2.35, 0.589307),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 6.857e-04, -1.785e-05, 1.337e-07, 0.0),
    2: (0.0, 1.245e-05, 4.332e-05, -2.496e-06, 2.846e-08),
    3: (0.0, -8.584e-04, 5.265e-05, -2.358e-06, 3.757e-08),
    4: (0.0, -5.578e-04, 2.103e-05, -1.279e-06, 2.561e-08),
    6: (-3.086, 2.039e-03, 4.064e-06, -6.349e-06, 0.0),
    7: (0.0, 2.608e-03, -2.719e-04, 6.875e-06, 0.0),
    8: (0.0, -3.757e-04, -1.586e-05, -2.524e-05, 1.921e-06),
    9: (0.0, -4.773e-03, 5.929e-04, -1.468e-04, 8.453e-06),
    10: (0.0, 7e-04, -2.357e-05, 9.282e-07, 2.171e-09),
    11: (0.0, 9.883e-04, -4.392e-05, 1.502e-06, 1.053e-09),
}  # fmt: skip


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (-40.448, 0.65, (1.76802, 49.2)),  # 1
        (6.825, 1.66, None),
        (10.108, 2.18, (1.63548, 23.9)),
        (43.316, d4, None),
        (INF, 0.55, None),  # 5: stop
        (5.221, 2.25, (1.4971, 81.6)),
        (-10.653, 0.05, None),
        (6.94, 1.83, (1.63548, 23.9)),
        (3.14, d9, None),
        (24.0, 1.9, (1.54358, 55.7)),  # 10
        (-23.407, d11, None),
        (INF, 0.3, (1.5168, 64.2)),
        (INF, 0.56, None),
        (INF, 0.5, (1.5168, 64.2)),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8670184B2/table-13")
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
