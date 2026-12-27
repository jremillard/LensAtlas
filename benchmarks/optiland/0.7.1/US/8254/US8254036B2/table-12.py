"""US8254036B2/table-12: thirty-element long-range zoom at three positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618

POSITIONS = {  # focal length, F-number, d8, d16, d23
    1: (33.171, 7.059, 28.907, 150.303, 2.473),
    2: (250.435, 7.061, 89.878, 68.143, 23.662),
    3: (1890.744, 17.495, 108.12, 4.961, 68.601),
}


def rows(d8, d16, d23):
    """radius, thickness, (index, Abbe number) or None for surfaces 1 to 55."""
    return [
        (233.6026, 2.9, (1.51633, 64.14)),
        (93.1487, 20.486, (1.618, 63.33)),
        (-3833.7762, 0.65, None),
        (191.658, 2.928, (1.834807, 42.71)),
        (78.1878, 17.551, (1.43875, 94.93)),
        (635.5842, 0.12, None),
        (84.7498, 14.21, (1.43875, 94.93)),
        (335.9694, d8, None),
        (175.2338, 1.304, (1.882997, 40.76)),
        (49.2827, 8.414, None),
        (131.2409, 1.75, (1.72342, 37.95)),
        (17.9408, 3.389, (1.92286, 18.9)),
        (34.6022, 3.273, None),
        (-56.1166, 2.733, (1.846609, 23.78)),
        (-23.5633, 1.2, (1.882997, 40.76)),
        (90.8451, d16, None),
        (73.4854, 4.856, (1.43875, 94.93)),
        (-74.1927, 0.12, None),
        (70.0324, 2.791, (1.903658, 31.32)),
        (34.9293, 5.792, (1.43875, 94.93)),
        (-176.776, 0.12, None),
        (60.0622, 4.266, (1.696797, 55.53)),
        (165.8201, d23, None),
        (INF, 0.6, None),
        (INF, 0.5, (1.516798, 64.2)),
        (INF, 1.033, None),
        (50.5827, 1.201, (1.882997, 40.76)),
        (17.832, 3.316, (1.698947, 30.13)),
        (93.2505, 1.022, None),
        (62.3932, 1.223, (1.620041, 36.26)),
        (37.5485, 2.498, None),
        (15.9019, 2.867, (1.48749, 70.23)),
        (34.9466, 2.761, None),
        (-122.4569, 1.2, (1.882997, 40.76)),
        (25.8067, 3, None),
        (18.2704, 3.195, (1.496999, 81.54)),
        (-59.5365, 2.429, None),
        (61.1442, 3.307, (1.808095, 22.76)),
        (-12.7863, 1.201, (1.84666, 23.78)),
        (32.5616, 7.022, None),
        (-678.118, 1.2, (1.788001, 47.37)),
        (7.1441, 2.078, (1.84666, 23.78)),
        (14.2896, 6.542, None),
        (107.1766, 2.823, (1.6727, 32.1)),
        (-22.524, 0.532, None),
        (60.5761, 3.656, (1.48749, 70.23)),
        (-15.3746, 1.2, (1.882997, 40.76)),
        (-130.3878, 0.153, None),
        (23.6367, 1.2, (1.785896, 44.2)),
        (18.0173, 10.541, None),
        (-117.9177, 1.498, (1.834807, 42.71)),
        (19.9485, 5.361, (1.496999, 81.54)),
        (-18.6671, 5, None),
        (INF, 1.2, (1.516329, 64.1)),
        (INF, 17.742, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


out = {}
for name, (focal, f_number, *spaces) in POSITIONS.items():
    lens = Optic("US8254036B2/table-12")
    lens.surfaces.add(index=0, thickness=INF)
    table = rows(*spaces)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i, radius=radius, thickness=thickness, is_stop=i == 24,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", focal / f_number)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(D, is_primary=True)
    out[f"f_{name}"] = value(lens.paraxial.f2())
print(json.dumps(out))
