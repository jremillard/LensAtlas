"""US9274326B2/embodiment-10: zoom lens, 9 elements, 3.4 to 18.83 mm, f/2.57 to 7.23. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14, d16, d20
    1: (3.3998, 2.57456, 32.2111, 11.9692, 2.3, 1.6, 0.5, 0.487836),
    2: (7.9973, 3.94536, None, 3.8733, 3.7051, 4.754, 0.1208, 0.518948),
    3: (18.8304, 7.22984, None, 0.5, 4.5, 13.7692, 0.1, 0.444945),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, -3.41446e-03, 2.42374e-04, -6.91185e-06, 7.09336e-08, 0.0, 0.0, 0.0),
    4: (0.0, -2.98265e-03, 2.26192e-04, -4.06884e-06, -9.20861e-09, 0.0, 0.0, 0.0),
    5: (0.0, -1.60318e-04, 6.93122e-05, -6.07853e-06, 4.28211e-07, -3.03173e-08, 1.13058e-09, -1.50921e-11),
    6: (0.0, -4.83725e-04, 1.09967e-04, -8.30018e-06, 1.83569e-07, -2.07628e-10, 0.0, 0.0),
    11: (0.0, -7.45206e-03, -1.91587e-03, -3.69489e-04, 7.79199e-06, 9.47513e-07, 0.0, 0.0),
    12: (0.0, -4.50078e-03, -2.4152e-03, -7.75872e-04, 5.69121e-05, 0.0, 0.0, 0.0),
    13: (0.0, -1.26864e-02, 1.58808e-03, -1.50148e-04, 9.54297e-06, 0.0, 0.0, 0.0),
    14: (0.0, -1.43538e-02, 1.7368e-03, -1.70727e-04, 9.50247e-06, 0.0, 0.0, 0.0),
    15: (0.0, -5.69331e-04, 2.82817e-05, -3.67676e-07, -8.31204e-09, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d16, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (17.0499, 0.3, (1.883, 40.8)),  # 1
        (6.3471, 3.5786, None),
        (49.9866, 0.3, (1.8047, 41)),
        (7.4881, 0.589, None),
        (8.1339, 1.3313, (2.102, 16.8)),  # 5
        (13.3848, d6, None),
        (INF, -0.2, None),  # 7: stop
        (3.5657, 2.8203, (1.5168, 64.2)),
        (-5.9889, 0.4, (2.00272, 19.3)),
        (-11.5969, 0.15, None),  # 10
        (2.7564, 0.6465, (1.52996, 55.8)),
        (2.2877, d12, None),
        (7.6077, 0.6, (1.52996, 55.8)),
        (5.0412, d14, None),
        (58.5891, 1.209, (1.8047, 41)),  # 15
        (-17.5875, d16, None),
        (-24.0272, 0.5, (1.52996, 55.8)),
        (-50.0, 0.31, None),
        (INF, 0.6, (1.5168, 64.2)),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9274326B2/embodiment-10")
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
