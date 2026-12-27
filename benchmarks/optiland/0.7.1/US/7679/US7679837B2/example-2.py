"""US7679837B2/example-2: zoom lens, 14 elements, 4.582 to 109.76 mm, f/2.88 to 4.42. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d22, d24, d30
    1: (4.582, 2.88, 39.485, 0.74, 22.616, 1.534, 2.07, 0.606516),
    2: (22.435, 3.878, None, 26.284, 5.936, 9.878, 7.559, 0.599397),
    3: (109.76, 4.422, None, 57.152, 2.0, 1.533, 20.326, 0.593901),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, 5.2401e-05, -6.8147e-07, 4.923e-08, -7.9254e-10),
    16: (0.0, -1.4397e-04, -4.9165e-07, -1.546e-08, 1.0397e-11),
    21: (0.0, -5.1585e-04, -7.5192e-06, -3.0845e-08, 5.6477e-10),
    22: (0.0, -3.3634e-04, -6.739e-06, 2.7337e-07, -2.6726e-09),
    23: (0.0, 7.5444e-05, -5.133e-06, 6.5022e-07, -3.0721e-08),
    24: (0.0, 9.142e-05, -6.0334e-06, 7.4282e-07, -3.5901e-08),
}  # fmt: skip


def rows(d5, d14, d22, d24, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (81.747, 1.6, (1.883, 40.8)),  # 1
        (39.993, 6.157, (1.48749, 70.5)),
        (-38695.242, 0.1, None),
        (40.756, 4.893, (1.497, 81.6)),
        (544.482, d5, None),  # 5
        (27.433, 1.015, (1.92286, 20.9)),
        (10.217, 3.42, None),
        (38.545, 1.02, (1.90366, 31.3)),
        (16.192, 2.823, None),
        (-26.078, 0.8, (1.757, 47.7)),  # 10
        (11.485, 3.83, (1.92286, 20.9)),
        (-24.62, 2.56, None),
        (-9.701, 0.8, (1.6935, 53.2)),
        (-31.564, d14, None),
        (INF, 1.3, None),  # 15: stop
        (9.226, 3.89, (1.58913, 61.2)),
        (-58.849, 1.991, None),
        (195.188, 1.817, (1.80518, 25.5)),
        (11.236, 2.437, (1.497, 81.6)),
        (-24.672, 2.338, None),  # 20
        (22.369, 5.052, (1.53048, 55.7)),
        (23.59, d22, None),
        (39.555, 0.617, (1.53048, 55.7)),
        (17.929, d24, None),
        (19.13, 1.723, (1.54814, 45.8)),  # 25
        (1213.16, 2.008, None),
        (INF, 0.6, (1.5168, 64.2)),
        (INF, 0.1, None),
        (INF, 0.5, (1.5168, 64.2)),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7679837B2/example-2")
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
