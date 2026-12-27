"""US8254036B2/table-1: zoom lens, 25 elements, 16.972 to 967.384 mm, f/3.6 to 9.04. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 24

POSITIONS = {  # focal length, F-number, d8, d16, d23
    1: (16.972, 3.6, 28.907, 150.303, 2.473),
    2: (128.133, 3.601, 89.878, 68.143, 23.662),
    3: (967.384, 9.042, 108.12, 4.961, 68.601),
}


def rows(d8, d16, d23):
    """Surfaces 1 to 47: radius, thickness, (index, Abbe number)."""
    return [
        (233.6026, 2.9, (1.51633, 64.14)),  # 1
        (93.1487, 20.486, (1.618, 63.33)),
        (-3833.7762, 0.65, None),
        (191.658, 2.928, (1.834807, 42.71)),
        (78.1878, 17.551, (1.43875, 94.93)),  # 5
        (635.5842, 0.12, None),
        (84.7498, 14.21, (1.43875, 94.93)),
        (335.9694, d8, None),
        (175.2338, 1.304, (1.882997, 40.76)),
        (49.2827, 8.414, None),  # 10
        (131.2409, 1.75, (1.72342, 37.95)),
        (17.9408, 3.389, (1.92286, 18.9)),
        (34.6022, 3.273, None),
        (-56.1166, 2.733, (1.846609, 23.78)),
        (-23.5633, 1.2, (1.882997, 40.76)),  # 15
        (90.8451, d16, None),
        (73.4854, 4.856, (1.43875, 94.93)),
        (-74.1927, 0.12, None),
        (70.0324, 2.791, (1.903658, 31.32)),
        (34.9293, 5.792, (1.43875, 94.93)),  # 20
        (-176.776, 0.12, None),
        (60.0622, 4.266, (1.696797, 55.53)),
        (165.8201, d23, None),
        (INF, 0.6, None),  # 24: stop
        (INF, 0.5, (1.516798, 64.2)),  # 25
        (INF, 1.033, None),
        (50.5827, 1.201, (1.882997, 40.76)),
        (17.832, 3.316, (1.698947, 30.13)),
        (93.2505, 1.022, None),
        (62.3932, 1.223, (1.620041, 36.26)),  # 30
        (37.5485, 2.498, None),
        (15.9019, 2.867, (1.48749, 70.23)),
        (34.9466, 2.761, None),
        (-122.4569, 1.2, (1.882997, 40.76)),
        (25.8067, 29.974, None),  # 35
        (107.1766, 2.823, (1.6727, 32.1)),
        (-22.524, 0.532, None),
        (60.5761, 3.656, (1.48749, 70.23)),
        (-15.3746, 1.2, (1.882997, 40.76)),
        (-130.3878, 0.153, None),  # 40
        (23.6367, 1.2, (1.785896, 44.2)),
        (18.0173, 10.541, None),
        (-117.9177, 1.498, (1.834807, 42.71)),
        (19.9485, 5.361, (1.496999, 81.54)),
        (-18.6671, 5.0, None),  # 45
        (INF, 1.2, (1.516329, 64.1)),
        (INF, 17.711, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8254036B2/table-1")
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
