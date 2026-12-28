"""US8085478B2/embodiment-3: zoom lens, 7 elements, 4.02 to 19.1 mm, f/2.73 to 6.06. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14
    1: (4.02, 2.73, 39.65, 13.05, 3.12, 4.0),
    2: (7.03, 3.81, 28.88, 6.19, 6.91, 4.02),
    3: (19.1, 6.06, 11.47, 0.42, 22.24, 3.92),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-256.017, 9.66865e-05, 1.8647e-06, -5.59595e-08, 3.31152e-10),
    2: (-2.50216, 1.42822e-03, -2.45712e-05, 9.9426e-07, -1.78646e-08),
    5: (-0.234319, -3.16178e-04, -6.5447e-06, 7.77388e-07, -4.10861e-08),
    13: (-659.795, 3.95186e-04, -3.30974e-05, 1.21213e-06, -1.8308e-08),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (-40.73, 1.05, (1.9, 48)),  # 1
        (6.281, 2.12, None),
        (10.941, 1.7, (1.94595, 18)),
        (22.988, d4, None),
        (5.891, 1.56, (1.9, 48)),  # 5
        (61.833, 0.2, None),
        (7.014, 1.1, (1.6968, 55.5)),
        (376.377, 0.4, (1.80518, 25.4)),
        (3.749, 0.8, None),
        (378.272, 0.9, (1.6968, 55.5)),  # 10
        (-14.946, 0.5, None),
        (INF, d12, None),  # 12: stop
        (47.747, 1.7, (1.6935, 53.2)),
        (-16.572, d14, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8085478B2/embodiment-3")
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
