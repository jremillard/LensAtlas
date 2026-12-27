"""US7907349B2/example-3: zoom lens, 10 elements, 5.1 to 48.87 mm, f/3.28 to 6.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d14, d16
    1: (5.1, 3.28, 40.985, 0.3, 16.97, 5.81, 2.71),
    2: (15.8, 5.11, None, 9.45, 8.5, 15.6, 2.4),
    3: (48.87, 6.15, None, 18.95, 1.9, 21.34, 3.57),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 1.02923e-05, -7.65535e-09, -3.7668e-11, 1.18482e-13, 0.0),
    4: (0.0, -4.67586e-04, 8.42186e-06, -4.77011e-08, -1.45532e-10, 3.01974e-12),
    5: (0.0, -5.90182e-04, -1.81768e-05, 1.29897e-06, -7.86655e-08, 1.18153e-09),
    8: (0.0, -2.79496e-04, -6.29157e-07, -3.19088e-07, 2.12719e-08, -5.57928e-10),
    10: (0.0, 8.26977e-05, -4.14285e-06, 9.03688e-06, -8.61447e-07, 5.45347e-08),
    11: (0.0, 1.14367e-03, 1.37227e-05, 1.20181e-05, -8.74882e-07, 8.10614e-08),
    17: (0.0, -6.75878e-04, 3.47904e-05, -3.62323e-06, 6.43945e-08, 0.0),
    18: (0.0, 1.33179e-03, -1.05913e-04, 8.70045e-08, 3.74188e-08, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (23.311, 1.0, (1.92286, 20.88)),  # 1
        (18.484, 3.9, (1.59201, 67.02)),
        (-94.596, d3, None),
        (6068.015, 0.8, (1.85135, 40.1)),
        (5.384, 3.1, None),  # 5
        (-40.473, 1.72, (1.94595, 17.98)),
        (-11.691, 0.7, (1.864, 40.58)),
        (-35.085, d8, None),
        (INF, 0.0, None),  # 9: stop
        (5.344, 2.66, (1.58313, 59.46)),  # 10
        (-36.178, 0.1, None),
        (7.608, 1.76, (1.497, 81.54)),
        (-6.207, 0.5, (1.60342, 38.03)),
        (4.052, d14, None),
        (18.403, 2.71, (1.497, 81.54)),  # 15
        (-18.642, d16, None),
        (46.247, 1.2, (1.497, 81.54)),
        (-37.893, 0.3, None),
        (INF, 0.4, (1.51633, 64.14)),
        (INF, 0.5, None),  # 20
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7907349B2/example-3")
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
