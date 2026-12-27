"""US10678034B2/example-6: zoom lens, 18 elements, 16.4 to 34 mm, f/2.88 to 2.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d13, d16, d21, d24, d32
    1: (16.4, 2.88, 54.0, 25.987, 7.006, 3.0, 2.0, 14.086, 26.43),
    2: (23.5, 2.88, None, 9.457, 12.655, 9.141, 3.664, 5.661, 35.126),
    3: (34.0, 2.93, None, 2.038, 5.93, 20.142, 2.0, 1.2, 45.401),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.52765e-06, -2.32063e-09, -3.31568e-12, 6.28041e-15),
    2: (-1.0, 8.5881e-06, -3.90468e-10, 8.78796e-11, -3.06104e-13),
    3: (0.0, -2.38304e-06, 2.33737e-10, 4.37038e-11, -1.95636e-13),
    24: (0.0, -1.34495e-06, -1.30741e-09, 1.88294e-11, -4.98252e-14),
    32: (0.0, 1.59358e-05, 1.01734e-08, 8.62033e-12, 3.21603e-14),
}  # fmt: skip


def rows(d8, d13, d16, d21, d24, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (151.57543, 3.0, (1.7669, 46.9)),  # 1
        (16.7164, 11.694, None),
        (-185.40568, 1.7, (1.7669, 46.9)),
        (99.91509, 2.17, None),
        (-274.1923, 1.7, (1.497, 81.7)),  # 5
        (49.1009, 1.36, None),
        (48.81906, 5.099, (1.7552, 27.6)),
        (-219.36815, d8, None),
        (46.26831, 4.082, (1.64769, 33.7)),
        (-187.68256, 0.1, None),  # 10
        (56.37531, 1.0, (1.84666, 23.8)),
        (19.88291, 4.835, (1.60342, 38)),
        (62.23978, d13, None),
        (50.91403, 6.157, (1.497, 81.7)),
        (-37.11951, 1.4, (1.84666, 23.8)),  # 15
        (-49.12403, d16, None),
        (INF, 3.263, None),  # 17: stop
        (-37.34848, 1.3, (1.90366, 31.3)),
        (339.67895, 1.232, None),
        (109.52156, 3.549, (1.84666, 23.8)),  # 20
        (-57.24803, d21, None),
        (-96.39093, 1.3, (1.804, 46.6)),
        (33.7048, 3.529, (1.80518, 25.4)),
        (130.78415, d24, None),
        (30.94169, 7.448, (1.497, 81.7)),  # 25
        (-51.16421, 0.1, None),
        (51.2638, 7.685, (1.497, 81.7)),
        (-28.22102, 1.5, (1.7495, 35.2)),
        (70.36935, 1.879, None),
        (44.3624, 6.229, (1.497, 81.7)),  # 30
        (-60.0, 2.0, (1.8061, 41)),
        (8552.2541, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10678034B2/example-6")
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
