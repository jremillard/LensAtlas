"""US12625353B2/example-8: zoom lens, 12 elements, 20.6 to 39 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d6, d17, d21
    1: (20.6, 4.1, 46.54, 18.34, 1.5, 2.88),
    2: (28.46, 4.1, None, 9.92, 0.59, 12.21),
    3: (39.0, 4.1, None, 1.5, 1.68, 19.54),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, 4.03365e-05, 2.61305e-07, 4.93537e-09),
    17: (0.0, 1.07782e-04, 1.53281e-07, 1.05584e-08),
    20: (0.0, -8.22161e-05, -2.0623e-07, -1.64392e-09),
    21: (0.0, -8.59697e-05, -2.0179e-08, -5.63818e-10),
}  # fmt: skip


def rows(d6, d17, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (53.207, 1.5, (1.56873, 63.1)),  # 1
        (16.622, 7.57, None),
        (-68.318, 1.05, (1.59282, 68.6)),
        (20.188, 1.88, None),
        (22.177, 4.81, (1.673, 38.1)),  # 5
        (303.175, d6, None),
        (-390.013, 3.82, (1.83481, 42.7)),
        (-22.157, 1.13, (1.85478, 24.8)),
        (-43.655, 2.83, None),
        (INF, 2.0, None),  # 10: stop
        (17.738, 5.0, (1.62012, 49.5)),
        (-24.982, 1.04, (1.72916, 54.7)),
        (-126.82, 0.62, None),
        (-36.879, 1.3, (1.63636, 35.4)),
        (22.093, 2.12, None),  # 15
        (20.258, 8.0, (1.497, 81.5)),
        (-23.259, d17, None),
        (23.181, 0.8, (1.834, 37.2)),
        (16.379, 8.72, None),
        (-38.27, 2.0, (1.5311, 55.9)),  # 20
        (-1000.082, d21, None),
        (-94.189, 3.24, (1.90043, 37.4)),
        (-44.336, 12.68, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12625353B2/example-8")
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
