"""US8000025B2/table-33: zoom lens, 12 elements, 4.301 to 47.429 mm, f/3.26 to 5.08. Optiland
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
    1: (4.3008, 3.25999, 42.8274, 0.305, 15.2479, 3.8106, 3.9209, 0.885662),
    2: (13.7797, 4.2706, None, 8.7502, 4.9989, 3.8386, 8.5758, 0.884748),
    3: (47.4286, 5.07866, None, 18.1561, 1.24, 12.8035, 2.9286, 0.875257),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    16: (-0.10812, -1.77933e-03, -2.1091e-04, 6.71009e-05, -2.73694e-05, 5.38864e-06, -5.55377e-07, 2.30717e-08),
    20: (0.0, -7.73857e-04, 6.08786e-05, -8.73181e-06, 2.05548e-07, 1.29957e-08, -4.94747e-10, 4.24877e-13),
    21: (0.0, -9.05532e-04, 7.99808e-05, -1.34302e-05, 7.25546e-07, -1.80811e-08, 3.9413e-10, -6.65585e-12),
}  # fmt: skip


def rows(d6, d12, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (28.997, 0.75, (1.84666, 23.8)),  # 1
        (19.091, 0.01, (1.56732, 42.8)),
        (19.091, 2.847, (1.497, 81.6)),
        (103.924, 0.15, None),
        (19.826, 2.179, (1.72916, 54.7)),  # 5
        (64.928, d6, None),
        (44.872, 0.4, (1.883, 40.8)),
        (5.187, 2.92, None),
        (-29.211, 0.4, (1.7859, 43.9)),
        (12.375, 0.475, None),  # 10
        (10.24, 1.341, (1.94595, 18)),
        (47.836, d12, None),
        (INF, 0.3, None),  # 13: stop
        (4.301, 1.767, (1.497, 81.6)),
        (8241.759, 1.156, None),  # 15
        (8.432, 1.399, (1.80359, 40.8)),
        (47.769, 0.01, (1.56732, 42.8)),
        (47.769, 0.4, (1.84666, 23.8)),
        (5.3, d19, None),
        (11.733, 1.578, (1.51788, 70.1)),  # 20
        (-1903.051, d21, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8000025B2/table-33")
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
