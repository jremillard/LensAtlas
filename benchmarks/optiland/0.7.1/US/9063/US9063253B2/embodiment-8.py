"""US9063253B2/embodiment-8: zoom lens, 14 elements, 92.73 to 64.27 mm, f/2.88 to 5.77. Optiland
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

POSITIONS = {  # focal length, F-number, object distance, d7, d13, d14, d16, d19, d27
    1: (92.73, 2.88, INF, 1.2001, 19.9758, 14.5889, 6.4281, 2.1476, 2.352),
    2: (81.26, 4.43, 214.241, 9.6636, 11.5123, 9.1257, 1.4208, 12.6181, 2.3642),
    3: (64.27, 5.77, 138.764, 19.0827, 2.0933, 1.7, 1.3855, 20.079, 2.2847),
}


def rows(d7, d13, d14, d16, d19, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (165.2099, 5.45, (1.72, 50.23)),  # 1
        (-137.3248, 0.15, None),
        (63.1705, 7.45, (1.437, 95.1)),
        (-94.534, 1.2, (1.84666, 23.78)),
        (1050.8885, 0.15, None),  # 5
        (41.6835, 4.4, (1.437, 95.1)),
        (221.2241, d7, None),
        (162.625, 1.2, (1.816, 46.62)),
        (32.8151, 5.0267, None),
        (-46.0876, 1.0, (1.48749, 70.24)),  # 10
        (40.0762, 3.5037, None),
        (61.5513, 3.0, (1.84666, 23.78)),
        (-2237.7282, d13, None),
        (INF, d14, None),  # 14: stop
        (317.4338, 3.2, (1.59282, 68.62)),  # 15
        (-80.716, d16, None),
        (105.292, 0.9, (1.72825, 28.46)),
        (29.5764, 6.5, (1.6779, 55.35)),
        (-95.3679, d19, None),
        (388.5153, 0.9, (1.58913, 61.13)),  # 20
        (22.7413, 2.7, (1.80518, 25.42)),
        (30.5439, 10.0791, None),
        (41.1691, 4.9, (1.72, 50.23)),
        (-190.284, 5.7513, None),
        (-79.9676, 1.2, (1.84666, 23.78)),  # 25
        (117.604, 43.4987, None),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US9063253B2/embodiment-8")
    lens.surfaces.add(index=0, thickness=distance)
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
for position, (focal, f_number, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, distance=distance)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
