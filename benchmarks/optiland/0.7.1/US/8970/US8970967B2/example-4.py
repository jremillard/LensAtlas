"""US8970967B2/example-4: zoom lens, 14 elements, 10.21 to 21.3 mm, f/4 to 5.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d2, d7, d13, d17, d25
    1: (10.21, 4.0, 53.23, 14.57, 23.63, 1.24, 11.45, 34.8),
    2: (15.66, 4.72, 41.1, 14.94, 8.92, 6.94, 5.75, 43.11),
    3: (21.3, 5.42, 32.67, 12.41, 3.34, 10.97, 1.71, 51.43),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.59761e-05, -5.07871e-08, 8.0074e-11, -6.98422e-14, 2.71642e-17),
    5: (0.0, 1.04678e-05, -1.8051e-07, 3.73075e-10, 1.0691e-12, -1.17062e-14),
    25: (0.0, 2.53754e-05, 1.08679e-07, -2.9483e-10, 2.78323e-12, 5.57681e-15),
}  # fmt: skip


def rows(d2, d7, d13, d17, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (-559.121, 3.5, (1.58313, 59.4)),  # 1
        (18.959, d2, None),
        (-130.418, 1.3, (1.7725, 49.6)),
        (21.266, 0.1, (1.67271, 16.7)),
        (16.383, 2.72, None),  # 5
        (21.165, 5.22, (1.84666, 23.8)),
        (71.531, d7, None),
        (66.634, 1.25, (1.83481, 42.7)),
        (14.299, 3.4, (1.51742, 52.4)),
        (-274.364, 1.54, None),  # 10
        (INF, 1.1, None),  # 11: stop
        (30.151, 1.79, (1.51823, 58.9)),
        (-34.255, d13, None),
        (-31.622, 0.8, (1.804, 46.6)),
        (42.866, 0.94, None),  # 15
        (35.291, 2.54, (1.84666, 23.8)),
        (-175.418, d17, None),
        (21.047, 5.58, (1.497, 81.5)),
        (-62.672, 1.0, (1.834, 37.2)),
        (37.505, 0.1, None),  # 20
        (32.789, 4.25, (1.43875, 94.9)),
        (-41.607, 0.15, None),
        (48.224, 1.0, (1.834, 37.2)),
        (15.535, 7.16, (1.48749, 70.2)),
        (-33.616, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8970967B2/example-4")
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
