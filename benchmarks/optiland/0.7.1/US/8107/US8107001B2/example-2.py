"""US8107001B2/example-2: zoom lens, 14 elements, 32.68 to 150.38 mm, f/3.39 to 4.21. Optiland
0.7.1.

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
    1: (32.68, 3.39, 20.205, 1.19, 29.87, 14.67, 40.53, 0.52),
    2: (77.68, 3.79, None, 22.72, 15.21, 13.89, 51.54, 0.47),
    3: (150.38, 4.21, None, 32.28, 2.0, 15.69, 60.1, 0.5),
}


def rows(d6, d13, d19, d25, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (68.42, 5.72, (1.48749, 70.23)),  # 1
        (INF, 0.05, None),
        (54.156, 1.8, (1.7552, 27.53)),
        (29.434, 1.5, (1.63387, 23.38)),
        (33.569, 8.99, (1.48749, 70.23)),  # 5
        (1728.235, d6, None),
        (-71.336, 0.99, (1.57135, 52.95)),
        (20.058, 3.38, None),
        (-37.416, 1.5, (1.48749, 70.23)),
        (21.53, 3.72, (1.80518, 25.46)),  # 10
        (INF, 0.95, None),
        (-59.647, 1.19, (1.8061, 33.27)),
        (583.809, d13, None),
        (INF, 1.5, None),  # 14: stop
        (60.888, 2.32, (1.755, 52.32)),  # 15
        (-226.953, 0.01, None),
        (28.226, 5.6739, (1.48749, 70.23)),
        (-41.749, 2.0, (1.80518, 25.46)),
        (-2329.704, d19, None),
        (42.094, 3.0, (1.72342, 37.99)),  # 20
        (18.874, 2.42, None),
        (-466.692, 3.0, (1.48749, 70.44)),
        (-65.602, 0.88, None),
        (23.286, 5.56, (1.53172, 48.84)),
        (162.961, d25, None),  # 25
        (INF, 4.57, (1.5168, 64.2)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8107001B2/example-2")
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
