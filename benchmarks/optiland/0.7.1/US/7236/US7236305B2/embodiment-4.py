"""US7236305B2/embodiment-4: zoom lens, 26 elements, 8.5 to 127.5 mm, f/1.7 to 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 22

POSITIONS = {  # focal length, F-number, d10, d18, d21
    1: (8.5, 1.7, 1.32, 51.65, 4.5),
    2: (127.5, 2.0, 50.12, 5.67, 1.68),
}


def rows(d10, d18, d21):
    """Surfaces 1 to 53: radius, thickness, (index, Abbe number)."""
    return [
        (-251.088, 2.0, (1.81265, 25.4)),  # 1
        (157.249, 7.22, None),
        (234.983, 10.06, (1.43985, 95)),
        (-158.211, 7.14, None),
        (162.538, 8.51, (1.49845, 81.5)),  # 5
        (-316.01, 0.2, None),
        (108.347, 7.3, (1.62287, 60.3)),
        (2254.334, 0.2, None),
        (61.427, 6.65, (1.62287, 60.3)),
        (128.524, d10, None),  # 10
        (78.912, 0.8, (1.83945, 42.7)),
        (15.768, 7.79, None),
        (-41.835, 0.8, (1.77621, 49.6)),
        (60.569, 1.99, None),
        (33.469, 5.33, (1.85501, 23.9)),  # 15
        (-41.646, 1.17, None),
        (-28.573, 0.8, (1.77621, 49.6)),
        (133.163, d18, None),
        (-27.765, 0.8, (1.77621, 49.6)),
        (41.769, 2.81, (1.85501, 23.9)),  # 20
        (-859.593, d21, None),
        (INF, 1.0, None),  # 22: stop
        (INF, 4.77, (1.51977, 52.4)),
        (-29.997, 0.1, None),
        (10119.58, 3.06, (1.58482, 40.8)),  # 25
        (-55.852, 0.1, None),
        (222.578, 6.34, (1.48915, 70.2)),
        (-25.903, 1.1, (1.80642, 35)),
        (572.44, 0.1, None),
        (44.407, 4.49, (1.62033, 63.3)),  # 30
        (-111.118, 3.3, None),
        (-145.684, 1.1, (1.88815, 40.8)),
        (54.946, 0.2, None),
        (43.066, 3.26, (1.81643, 22.8)),
        (106.473, 2.94, None),  # 35
        (INF, 30.0, (1.83945, 42.7)),
        (INF, 2.61, None),
        (-90.109, 1.5, (1.88815, 40.8)),
        (56.292, 15.26, (1.58482, 40.8)),
        (-44.395, 0.19, None),  # 40
        (-136.321, 11.6, (1.70442, 30.1)),
        (-124.068, 1.4, None),
        (36.983, 3.33, (1.88815, 40.8)),
        (24.527, 8.26, (1.48915, 70.2)),
        (-131.955, 0.2, None),  # 45
        (45.779, 6.77, (1.48915, 70.2)),
        (-43.729, 1.2, (1.88815, 40.8)),
        (49.827, 0.19, None),
        (32.761, 6.19, (1.48915, 70.2)),
        (-61.542, 4.69, None),  # 50
        (INF, 30.0, (1.60718, 38)),
        (INF, 16.2, (1.51825, 64.2)),
        (INF, 8.236882, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7236305B2/embodiment-4")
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
