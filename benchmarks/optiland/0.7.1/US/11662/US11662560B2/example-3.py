"""US11662560B2/example-3: zoom lens, 7 elements, 20.01 to 43.64 mm, f/4.6 to 6.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d11, d13, d15
    1: (20.01, 4.6, 31.79, 30.36, 1.63, 4.57, 32.94),
    2: (28.0, 5.23, 26.01, 15.77, 1.73, 4.46, 38.93),
    3: (43.64, 6.5, 17.38, 2.7, 1.94, 4.26, 50.55),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.06687e-05, -2.4019e-07, 2.29892e-09, -6.11185e-12),
    4: (0.0, -9.59718e-06, -2.74436e-07, 2.73461e-09, -7.90906e-12),
    14: (0.0, -1.65669e-04, -5.36961e-07, -3.86282e-08, 9.59619e-10),
    15: (0.0, -7.58667e-05, -5.73278e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (43.041, 1.0, (1.6779, 55.3)),  # 1
        (14.587, 6.28, None),
        (-123.45, 1.7, (1.5311, 55.9)),
        (83.324, 0.4, None),
        (22.516, 1.98, (2.00069, 25.5)),  # 5
        (30.884, d6, None),
        (111.17, 1.73, (1.72916, 54.7)),
        (-49.476, 1.0, None),
        (INF, 1.5, None),  # 9: stop
        (15.304, 2.5, (1.72916, 54.7)),  # 10
        (55.762, d11, None),
        (-414.445, 0.7, (1.85478, 24.8)),
        (21.52, d13, None),
        (-24.745, 2.37, (1.5439, 56.1)),
        (-13.273, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11662560B2/example-3")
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
