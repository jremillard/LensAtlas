"""US8149297B2/embodiment-2: zoom lens, 12 elements, 4.301 to 47.415 mm, f/3.26 to 5.08. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d19, d21, d23
    1: (4.3006, 3.26027, 42.8331, 0.305, 15.2479, 3.8073, 3.9242, 0.886644),
    2: (13.7819, 4.27212, None, 8.7502, 4.9989, 3.8429, 8.576, 0.888072),
    3: (47.4146, 5.07918, None, 18.1561, 1.24, 12.7973, 2.9364, 0.882815),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    16: (-0.10812, -1.77815e-03, -2.10683e-04, 6.70181e-05, -2.73725e-05, 5.38765e-06, -5.55279e-07, 2.30717e-08),
    20: (0.0, -7.73195e-04, 6.10146e-05, -8.73485e-06, 2.05233e-07, 1.29977e-08, -4.93132e-10, 4.24886e-13),
    21: (0.0, -9.05532e-04, 7.99808e-05, -1.34302e-05, 7.25546e-07, -1.80811e-08, 3.9413e-10, -6.65586e-12),
}  # fmt: skip


def rows(d6, d12, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (28.995, 0.75, (1.84666, 23.8)),  # 1
        (19.087, 0.01, (1.56732, 42.8)),
        (19.087, 2.847, (1.497, 81.6)),
        (103.924, 0.15, None),
        (19.826, 2.179, (1.72916, 54.7)),  # 5
        (64.932, d6, None),
        (44.877, 0.4, (1.883, 40.8)),
        (5.186, 2.92, None),
        (-29.162, 0.4, (1.7859, 43.9)),
        (12.336, 0.475, None),  # 10
        (10.214, 1.341, (1.94595, 18)),
        (47.834, d12, None),
        (INF, 0.3, None),  # 13: stop
        (4.301, 1.767, (1.497, 81.6)),
        (8241.759, 1.156, None),  # 15
        (8.434, 1.399, (1.80359, 40.8)),
        (47.786, 0.01, (1.56732, 42.8)),
        (47.786, 0.4, (1.84666, 23.8)),
        (5.3, d19, None),
        (11.733, 1.578, (1.51788, 70.1)),  # 20
        (-1903.051, d21, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8149297B2/embodiment-2")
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
