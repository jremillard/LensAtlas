"""US10788653B2/example-5: camera lens, 11 elements, 25.756 mm, f/2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 25.756 / 2.82

ROWS = [  # radius, thickness, (index, Abbe number)
    (53.45838, 2.48, (1.8061, 40.93)),  # 1
    (-566.43434, 2.33, None),
    (58.98162, 1.0, (1.53775, 74.7)),
    (11.45178, 5.703, None),
    (60.18258, 3.39, (1.91865, 19.07)),  # 5
    (375.07745, 8.257, None),
    (INF, 3.522, None),  # 7: stop
    (-17.73423, 7.776, (1.73492, 39)),
    (50.10187, 3.397, (1.59522, 67.73)),
    (-20.4955, 0.2, None),  # 10
    (-620.83841, 2.219, (1.75202, 52.8)),
    (-27.63137, 0.2, None),
    (33.45951, 2.3, (1.53618, 74.43)),
    (-189.93249, 0.2, None),
    (17.48574, 2.417, (1.52139, 76.71)),  # 15
    (46.71096, 3.13, None),
    (238.16661, 1.0, (1.85, 22.5)),
    (12.50698, 9.272, None),
    (-3719.28107, 2.531, (1.95906, 17.47)),
    (-33.97888, 1.78, None),  # 20
    (-18.0497, 7.396, (1.65046, 41.59)),
    (-16.90555, 10.0, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 3.848, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10788653B2/example-5")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[21:-1])
)
print(json.dumps(out))
