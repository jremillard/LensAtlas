"""US10432870B2/table-12: 23-element telephoto zoom at three positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876
HALF_FIELD_1 = 3.954

POSITIONS = {  # focal length, F-number, d5, d10, d17, d21, d24
    1: (308.675, 5.768, 68.235, 37.096, 21.564, 11.33, 14.666),
    2: (424.019, 6.129, 85.837, 19.426, 21.633, 9.457, 16.539),
    3: (582.642, 6.489, 97.738, 1.0, 28.158, 2.067, 23.929),
}


def rows(d5, d10, d17, d21, d24):
    """(radius, thickness, (index, Abbe number) or None) for surfaces 1 to 41."""
    return [
        (224.0638, 3, (1.80611, 40.73)),
        (97.8876, 12.047, (1.497, 81.61)),
        (2010.142, 0.3, None),
        (107.2356, 12.114, (1.497, 81.61)),
        (-1562.7396, d5, None),
        (-322.4481, 2, (1.72916, 54.67)),
        (66.576, 5.906, None),
        (-79.0361, 2, (1.53775, 74.7)),
        (89.7454, 4.279, (1.84666, 23.78)),
        (1411.1732, d10, None),
        (173.9808, 6.367, (1.497, 81.61)),
        (-89.7756, 0.3, None),
        (86.4438, 5.787, (1.497, 81.61)),
        (-283.5888, 0.3, None),
        (64.8192, 7.301, (1.497, 81.61)),
        (-116.5409, 1.8, (1.8919, 37.13)),
        (135.7988, d17, None),
        (64.0458, 1.5, (1.84666, 23.78)),
        (37.8489, 5.033, (1.62004, 36.3)),
        (2061.0242, 2.052, None),
        (INF, d21, None),
        (-839.1256, 2.638, (1.84666, 23.78)),
        (-74.8969, 1, (1.72916, 54.67)),
        (49.7222, d24, None),
        (-137.5818, 1, (1.92286, 20.88)),
        (30.8152, 3.93, (1.64769, 33.84)),
        (-29.2245, 1.109, None),
        (-305.8806, 3.693, (1.72047, 34.71)),
        (-17.4192, 1, (1.72916, 54.67)),
        (33.4726, 1.99, None),
        (37.5436, 4.852, (1.60342, 38.01)),
        (-19.7172, 1, (1.83481, 42.72)),
        (46.4857, 0.3, None),
        (28.1946, 3.4, (1.5927, 35.45)),
        (236.603, 19.954, None),
        (34.5155, 3.745, (1.58144, 40.89)),
        (87.3136, 10.762, None),
        (-27.4153, 1.5, (1.95375, 32.32)),
        (-47.5046, 26.001, None),
        (INF, 2.5, (1.5168, 64.2)),
        (INF, 1, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0):
    lens = Optic("US10432870B2/table-12")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == 21,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    if angle:
        lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {}
for p, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number, HALF_FIELD_1 if p == 1 else 0.0)
    out[f"f_{p}"] = value(lens.paraxial.f2())
    if p == 1:
        lens.ray_tracer.set_aiming("robust")
        out["ih_1"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
