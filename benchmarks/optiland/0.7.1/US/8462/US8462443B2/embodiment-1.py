"""US8462443B2/embodiment-1: zoom lens, 8 elements, 6.797 to 44.45 mm, f/3.38 to 6.26. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15, d17
    1: (6.7966, 3.37524, 30.8736, 0.6, 17.2604, 2.4311, 7.1669, 0.497643),
    2: (14.4264, 3.90094, None, 8.603, 7.1565, 3.7617, 8.8889, 0.511974),
    3: (44.45, 6.26203, None, 17.7617, 1.3, 20.611, 2.9987, 0.495864),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 6.35805e-06, 3.23164e-07, 0.0, 0.0),
    5: (-2.54216, 1.28993e-03, -1.6196e-05, 3.66074e-07, -1.38864e-09),
    9: (-0.378055, 5.10493e-05, 1.60037e-05, -2.91615e-06, 2.64245e-07),
    14: (0.0, 2.8441e-05, 1.40555e-06, -3.29006e-08, 0.0),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (23.27352, 0.8, (1.84666, 23.8)),  # 1
        (16.49277, 3.2, (1.72916, 54.7)),
        (117.7034, d3, None),
        (-551.7828, 1.2, (1.85976, 40.6)),
        (5.89716, 1.94, None),  # 5
        (8.72337, 1.7, (1.94595, 18)),
        (14.57504, d7, None),
        (INF, 0.0, None),  # 8: stop
        (4.53459, 2.5, (1.77377, 47.2)),
        (15.97304, 0.4, (1.80518, 25.5)),  # 10
        (3.86773, 0.5, None),
        (11.87353, 1.8, (1.72916, 54.7)),
        (-75.00131, d13, None),
        (14.48408, 1.8, (1.58913, 61.3)),
        (-104.9085, d15, None),  # 15
        (INF, 1.0, (1.5168, 64.2)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8462443B2/embodiment-1")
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
