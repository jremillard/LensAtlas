"""US8243370B2/example-2: zoom lens, 7 elements, 6.18 to 21.84 mm, f/2.06 to 5.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d14, d16
    1: (6.18, 2.06, 33.39, 17.03, 4.29, 3.48),
    2: (14.0, 3.66, 18.29, 5.13, 14.31, 3.46),
    3: (21.84, 5.05, 11.96, 1.76, 24.33, 3.43),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-754512000.0, -1.25186e-04, 2.51878e-06, -1.5064e-08, -4.033e-11),
    2: (-2.25189, 5.48165e-04, -8.14113e-06, 2.62368e-07, -3.31116e-09),
    7: (-0.106452, -6.30887e-05, 7.32454e-07, 9.99854e-09, 3.43511e-09),
    8: (2335.96, 7.60935e-05, 8.95825e-07, 1.71344e-07, -2.35377e-09),
}  # fmt: skip


def rows(d4, d14, d16):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 1.4, (1.84954, 40.1)),  # 1
        (6.548, 2.68, None),
        (12.502, 1.9, (1.94595, 18)),
        (25.149, d4, None),
        (INF, 0.0, None),  # 5: stop
        (INF, 0.4, None),
        (7.948, 2.7, (1.7433, 49.3)),
        (234.393, 0.2, None),
        (6.765, 1.95, (1.51633, 64.1)),
        (48.513, 0.6, (1.80518, 25.4)),  # 10
        (4.664, 3.15, None),
        (14.433, 1.65, (1.71999, 50.2)),
        (453.833, 0.35, None),
        (INF, d14, None),
        (15.848, 2.0, (1.48749, 70.2)),  # 15
        (-369.084, d16, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 0.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8243370B2/example-2")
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
