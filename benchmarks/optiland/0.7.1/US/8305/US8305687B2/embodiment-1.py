"""US8305687B2/embodiment-1: eighteen-element telephoto zoom at two positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876

POSITIONS = {  # focal length, F-number, half field, d9, d16, d21, d31
    1: (72.1, 2.9, 17.18, 2.52, 41.032, 11.101, 55.709),
    2: (203.6, 2.9, 5.89, 40.387, 2.193, 12.074, 55.576),
}


def rows(d9, d16, d21, d31):
    """(radius, thickness, (index, Abbe number) or None) for surfaces 1 to 33."""
    return [
        (166.159, 2.2, (1.83481, 42.7)),
        (76.1, 10.0, (1.48749, 70.4)),
        (536.464, 0.1, None),
        (75.213, 7.5, (1.497, 81.6)),
        (196.258, 14.16, None),
        (79.852, 2.5, (1.7552, 27.5)),
        (60.168, 1.504, None),
        (70.364, 9.63, (1.56883, 56.0)),
        (INF, d9, None),
        (INF, 1.9, (1.7552, 27.5)),
        (34.203, 5.977, None),
        (-118.471, 1.8, (1.48749, 70.4)),
        (37.723, 7.0, (1.92286, 20.9)),
        (INF, 2.322, None),
        (-66.898, 1.9, (1.8061, 40.7)),
        (INF, d16, None),
        (-453.178, 5.0, (1.497, 81.6)),
        (-100.675, 0.2, None),
        (119.119, 8.0, (1.48749, 70.4)),
        (-49.011, 2.0, (1.7495, 35.0)),
        (-103.52, d21, None),
        (INF, 1.0, None),
        (47.456, 2.0, (1.80518, 25.5)),
        (24.773, 9.5, (1.6968, 55.5)),
        (81.283, 11.05, None),
        (56.143, 12.93, (1.84666, 23.8)),
        (-37.436, 3.0, (1.72342, 38.0)),
        (34.261, 10.463, None),
        (64.857, 9.0, (1.48749, 70.4)),
        (-28.132, 2.2, (1.84666, 23.8)),
        (-95.253, d31, None),
        (INF, 3.0, (1.51872, 64.2)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8305687B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == 22,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {}
for p, (focal, f_number, angle, *spaces) in POSITIONS.items():
    out[f"f_{p}"] = value(build(rows(*spaces), focal / f_number, angle).paraxial.f2())
print(json.dumps(out))
