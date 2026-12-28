"""US12174356B2/table-2: zoom lens, 7 elements, 18.53 to 43.65 mm, f/4.56 to 6.5. Optiland 0.7.1.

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
    1: (18.53, 4.56, 33.78, 28.48, 1.53, 8.52, 28.48),
    2: (30.0, 5.48, 24.48, 10.86, 1.64, 8.41, 38.21),
    3: (43.65, 6.5, 17.38, 1.48, 2.28, 7.77, 47.77),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.41463e-04, 7.66013e-07, -1.2719e-09, -1.10963e-11),
    4: (0.0, -1.69055e-04, 8.63631e-07, -2.53183e-09, -7.27576e-12),
    14: (0.0, -9.44164e-06, 5.54551e-07, -1.94972e-08, 2.35602e-10),
    15: (0.0, 3.12388e-05, 2.318e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (26.941, 1.0, (1.63854, 55.4)),  # 1
        (12.045, 7.49, None),
        (-1000.0, 1.7, (1.5311, 55.9)),
        (33.26, 0.4, None),
        (46.469, 1.94, (1.84666, 23.8)),  # 5
        (174.749, d6, None),
        (139.916, 1.73, (1.6968, 55.5)),
        (-44.483, 1.0, None),
        (INF, 1.5, None),  # 9: stop
        (16.314, 2.57, (1.7725, 49.6)),  # 10
        (156.41, d11, None),
        (-384.505, 0.7, (1.84666, 23.8)),
        (20.582, d13, None),
        (-312.236, 2.08, (1.5311, 55.9)),
        (-28.811, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12174356B2/table-2")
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
