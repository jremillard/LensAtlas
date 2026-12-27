"""US8279531B2/table-57: zoom lens, 9 elements, 5.06 to 15.18 mm, f/3.42 to 6.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d7, d15, d17, d21
    1: (5.06, 3.42036, 41.0695, 11.1644, 3.6, 2.6, 0.369762),
    2: (8.76, 4.64963, None, 5.8484, 4.909, 6.607, 0.349667),
    3: (15.18, 6.09956, None, 0.9, 9.7442, 6.7202, 0.382038),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.01532e-04, 6.38228e-06, -7.4156e-08, 0.0),
    2: (0.0, 1.33841e-05, 6.04275e-06, 3.07502e-07, -4.24528e-09),
    9: (-0.855586, 2.51345e-04, -6.61856e-06, 1.04518e-06, -4.26656e-08),
    14: (0.0, -1.30679e-03, -3.99207e-07, -1.18313e-06, 0.0),
    16: (0.0, -5.52385e-05, 2.81045e-05, -2.69002e-06, 0.0),
    18: (0.0, 7.91723e-04, -3.20236e-06, 7.90273e-08, 0.0),
    19: (0.0, 1.29141e-03, -1.2834e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d15, d17, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (32.169, 0.5, (1.85976, 40.6)),  # 1
        (8.0546, 2.4, None),
        (INF, 8.2, (1.90366, 31.3)),
        (INF, 1.7948, None),
        (-7.293, 0.4, (1.72916, 54.7)),  # 5
        (51.6702, 1.2561, (1.84666, 23.8)),
        (-16.0168, d7, None),
        (INF, -0.2, None),  # 8: stop
        (6.3161, 1.7924, (1.51443, 63.3)),
        (-31.9471, 1.1553, None),  # 10
        (14.4763, 1.6869, (1.497, 81.6)),
        (-9.2339, 0.4, (1.8061, 33.3)),
        (12.3764, 0.3422, None),
        (12.6419, 1.6891, (1.51443, 63.3)),
        (-9.6528, d15, None),  # 15
        (-18.0253, 1.0, (1.60602, 57.4)),
        (9.4154, d17, None),
        (12.0459, 2.3188, (1.60602, 57.4)),
        (-37.5226, 3.0, None),
        (INF, 0.9, (1.5168, 64.2)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8279531B2/table-57")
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
