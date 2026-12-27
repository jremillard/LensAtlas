"""US7532410B2/embodiment-3: zoom lens, 11 elements, 14.7 to 17.64 mm, f/1.6 to 1.8. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d8, d10, d12, d19, d23
    1: (14.7, 1.6, 8.32, 23.62, 1.0, 0.94, -0.111682),
    2: (17.64, 1.8, 0.99, 24.07, 4.63, 4.18, -0.154811),
}


def rows(d8, d10, d12, d19, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (55.427, 4.09, (1.83114, 44.9)),  # 1: stop
        (495.016, 1.0, None),
        (39.306, 1.5, (1.72502, 55.2)),
        (15.36, 6.43, None),
        (-45.783, 1.5, (1.8451, 37.2)),  # 5
        (32.803, 9.65, None),
        (-71.472, 2.9, (1.69367, 30.5)),
        (-29.917, d8, None),
        (58.691, 2.7, (1.84508, 30.5)),
        (-161.939, d10, None),  # 10
        (140.944, 3.61, (1.55788, 62.8)),
        (-29.748, d12, None),
        (26.535, 1.2, (1.84526, 22.7)),
        (18.771, 4.34, None),
        (-14.378, 1.2, (1.83623, 23.2)),  # 15
        (40.864, 5.48, (1.62823, 60.1)),
        (-24.271, 0.2, None),
        (251.937, 6.09, (1.54097, 63.4)),
        (-23.896, d19, None),
        (39.378, 4.16, (1.84513, 22.7)),  # 20
        (-764.975, 11.0, None),
        (INF, 24.2, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7532410B2/embodiment-3")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
