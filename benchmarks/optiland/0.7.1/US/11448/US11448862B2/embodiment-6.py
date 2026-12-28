"""US11448862B2/embodiment-6: zoom lens, 14 elements, 100.04 to 387.8 mm, f/5.77 to 8.24. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d5, d9, d14, d20, d23, d25, d27
    1: (100.04, 5.77, 12.2, 1.5, 17.91, 27.39, 25.74, 8.32, 24.16, 10.02),
    2: (198.04, 7.1, 6.23, 45.06, 19.3, 16.67, 13.16, 20.9, 15.38, 28.12),
    3: (387.8, 8.24, 3.19, 71.5, 2.97, 12.79, 0.62, 33.44, 1.48, 62.23),
}


def rows(d5, d9, d14, d20, d23, d25, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (86.618, 4.72, (1.43875, 94.7)),  # 1
        (1260.642, 0.1, None),
        (74.128, 1.7, (1.883, 40.8)),
        (50.653, 6.14, (1.43875, 94.7)),
        (322.719, d5, None),  # 5
        (INF, 3.48, None),
        (-149.961, 1.15, (1.72916, 54.7)),
        (23.539, 2.61, (1.85883, 30)),
        (51.195, d9, None),
        (INF, 0.27, None),  # 10: stop
        (45.951, 3.8, (1.497, 81.5)),
        (-41.869, 5.61, None),
        (-30.486, 0.8, (1.755, 52.3)),
        (-103.796, d14, None),
        (1385.106, 0.8, (1.98612, 16.5)),  # 15
        (71.115, 0.32, None),
        (103.26, 3.74, (1.51742, 52.2)),
        (-37.827, 0.15, None),
        (48.317, 2.4, (1.6727, 32.1)),
        (975.142, d20, None),  # 20
        (198.064, 1.0, (1.95375, 32.3)),
        (23.309, 2.35, (1.98612, 16.5)),
        (36.256, d23, None),
        (-139.52, 2.24, (1.6727, 32.1)),
        (-55.923, d25, None),  # 25
        (-47.418, 1.0, (1.497, 81.5)),
        (572.236, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11448862B2/embodiment-6")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
