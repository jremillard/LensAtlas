"""US8004772B2/table-20: zoom lens, 8 elements, 4.593 to 24.602 mm, f/2.91 to 6.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d19
    1: (4.5928, 2.90896, 43.5348, 13.7226, 2.252, 3.9365, 0.404823),
    2: (10.295, 4.74737, None, 4.3, 9.2104, 3.5152, 0.361425),
    3: (24.6021, 6.91879, None, 0.2, 24.8417, 0.9346, 0.373689),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -5.5274e-06, 1.34755e-06, -2.37945e-08, 6.53313e-12, 0.0, 0.0),
    2: (-1.51232, 9.13792e-04, 1.00193e-05, -3.69775e-06, 2.88686e-07, -9.37576e-09, 1.08259e-10),
    3: (0.0, 1.27176e-04, 7.89593e-06, -2.36128e-06, 1.72237e-07, -5.38467e-09, 6.18081e-11),
    5: (0.0, -7.0696e-04, -3.25988e-07, -9.87767e-06, 2.42687e-06, -3.19796e-07, 1.7021e-08),
    14: (0.0, 3.70421e-04, -5.43849e-05, 1.64888e-06, 1.80901e-09, -5.31193e-09, 0.0),
    15: (0.0, 5.24695e-04, -4.63237e-05, 1.20665e-06, 4.10694e-09, -4.23522e-09, 0.0),
}  # fmt: skip


def rows(d4, d13, d15, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (133.912, 1.06, (1.85976, 40.6)),  # 1
        (5.429, 1.732, None),
        (9.156, 1.98, (1.99537, 20.7)),
        (17.36, d4, None),
        (4.974, 1.55, (1.80434, 40.8)),  # 5
        (117.925, 0.15, None),
        (13.339, 1.05, (1.72916, 54.7)),
        (-20.65, 0.01, (1.56732, 42.8)),
        (-20.65, 0.4, (1.76182, 26.6)),
        (3.748, 0.583, None),  # 10
        (17.95, 1.03, (1.6968, 55.5)),
        (-25.802, 0.4, None),
        (INF, d13, None),  # 13: stop
        (-116.084, 1.407, (1.68863, 52.8)),
        (-12.283, d15, None),  # 15
        (INF, 0.28, (1.5168, 64.2)),
        (INF, 0.5, None),
        (INF, 0.5, (1.5168, 64.2)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004772B2/table-20")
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
