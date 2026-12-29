"""US5633759A/table-6: zoom lens, 13 elements, 76.9 to 292.5 mm, f/4.6 to 5.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d5, d9, s9, d19, d23
    1: (76.9, 4.6, 2.31, 32.751, 30.251, 33.954, 39.032),
    2: (154.4, 5.87, 34.36, 14.826, 12.326, 19.829, 67.2991),
    3: (292.5, 5.87, 63.275, 5.029, 2.529, 0.711, 96.0258),
}


def rows(d5, d9, s9, d19, d23):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (72.631, 5.7, (1.48749, 70.44)),  # 1
        (720.269, 0.1, None),
        (77.246, 2.5, (1.72342, 37.99)),
        (39.588, 8.68, (1.48749, 70.44)),
        (359.905, d5, None),  # 5
        (-134.793, 1.4, (1.7725, 49.62)),
        (32.71, 6.0, None),
        (44.493, 2.55, (1.75, 25.14)),
        (248.917, s9, None),
        (INF, d9 - s9, None),  # 10: stop
        (-38.615, 1.4, (1.6968, 55.46)),
        (48.306, 2.9, (1.59551, 39.22)),
        (-96.873, 6.6, None),
        (-206.323, 2.7, (1.51823, 58.96)),
        (-42.442, 0.2, None),  # 15
        (INF, 1.4, (1.75, 25.14)),
        (35.9, 4.7, (1.51823, 58.96)),
        (-61.261, 0.2, None),
        (45.763, 3.91, (1.51823, 58.96)),
        (-75.456, d19, None),  # 20
        (3594.536, 2.7, (1.75, 25.14)),
        (-54.749, 1.37, None),
        (-51.853, 1.4, (1.7725, 49.62)),
        (42.152, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US5633759A/table-6")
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
