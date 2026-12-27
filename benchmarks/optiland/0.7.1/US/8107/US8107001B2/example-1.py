"""US8107001B2/example-1: zoom lens, 14 elements, 41 to 147.97 mm, f/3.51 to 4.39. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d6, d13, d19, d25, d27
    1: (41.0, 3.51, 15.925, 4.47, 29.87, 14.67, 40.53, 0.53),
    2: (81.24, 3.95, None, 27.3584, 15.21, 13.89, 51.54, 0.35),
    3: (147.97, 4.39, None, 41.64, 2.0, 15.69, 60.1, 0.36),
}


def rows(d6, d13, d19, d25, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (85.115, 5.32, (1.48749, 70.23)),  # 1
        (-294.647, 0.05, None),
        (66.774, 1.8, (1.7552, 27.53)),
        (34.329, 1.5, (1.63387, 23.38)),
        (40.965, 5.3, (1.48749, 70.23)),  # 5
        (170.709, d6, None),
        (-101.271, 1.0, (1.51742, 52.43)),
        (40.517, 2.78, None),
        (-42.402, 0.79, (1.48749, 70.23)),
        (27.249, 3.05, (1.80518, 25.46)),  # 10
        (-171.5, 0.66, None),
        (-68.731, 0.92, (1.8061, 33.27)),
        (70.141, d13, None),
        (INF, 1.5, None),  # 14: stop
        (73.699, 2.17, (1.755, 52.32)),  # 15
        (-193.105, 0.02, None),
        (36.479, 4.32, (1.51823, 58.9)),
        (-37.139, 2.0, (1.80518, 25.46)),
        (-154.4095, d19, None),
        (50.617, 3.0, (1.72342, 37.99)),  # 20
        (22.887, 2.42, None),
        (-254.02, 3.0, (1.48749, 70.44)),
        (-47.117, 0.89, None),
        (25.254, 5.56, (1.53172, 48.84)),
        (54.283, d25, None),  # 25
        (INF, 4.57, (1.5168, 64.2)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8107001B2/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
