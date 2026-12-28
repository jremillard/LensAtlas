"""US8514495B2/table-13: zoom lens, 6 elements, 4 to 11.4 mm, f/3.5 to 5.9. Optiland 0.7.1.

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
    1: (4.0, 3.5, 34.7, 8.378, 2.187, 3.174, 1.000097),
    2: (5.05, 4.0, 25.9, 6.364, 4.346, 3.029, 1.000317),
    3: (11.4, 5.9, 10.8, 0.292, 1.187, 12.26, 1.00014),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.415e-03, 0.0, 0.0, 0.0),
    7: (0.0, 1.446e-03, 0.0, 0.0, 0.0),
    10: (0.0, 5.525e-04, -1.559e-04, 9.051e-06, 0.0),
    11: (0.0, 2.841e-04, -4.881e-05, 2.409e-06, 0.0),
    12: (0.0, 1.304e-04, 4.471e-04, -7.823e-05, 4.892e-06),
    13: (0.0, -5.8e-03, 5.656e-03, -1.023e-03, 1.286e-04),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, (index, Abbe number)."""
    return [
        (-21.004, 0.5, (1.6968, 55.5)),  # 1
        (4.728, 1.673, None),
        (5.979, 5.069, (1.63548, 23.9)),
        (10.551, d4, None),
        (INF, 0.0, None),  # 5: stop
        (4.815, 1.168, (1.59201, 67)),
        (-7.943, 0.4, None),
        (28.696, 0.705, (1.60641, 27.2)),
        (4.875, d9, None),
        (INF, 0.952, (1.54358, 55.7)),  # 10
        (-15.092, d11, None),
        (10.239, 4.423, (1.60641, 27.2)),
        (8.5, d13, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8514495B2/table-13")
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
