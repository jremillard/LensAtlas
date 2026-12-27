"""US10139600B2/example-5: camera lens, 15 elements, 109.94 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 109.94 / 2.07

ROWS = [  # radius, thickness, (index, Abbe number)
    (118.8923, 3.45, (1.95375, 32.32)),  # 1
    (265.6927, 0.1, None),
    (90.8382, 5.9804, (1.59282, 68.62)),
    (-543.6406, 0.2822, None),
    (INF, 1.8501, (1.51742, 52.43)),  # 5
    (53.3507, 5.98, (1.883, 39.22)),
    (204.648, 1.4219, None),
    (INF, 1.7715, (1.6398, 34.49)),
    (31.6829, 10.4552, (1.55032, 75.5)),
    (INF, 5.9804, None),  # 10
    (INF, 4.4967, None),  # 11: stop
    (-297.714, 3.2827, (2.1042, 17.02)),
    (-81.2978, 1.2291, (1.883, 39.22)),
    (50.0806, 17.4796, None),
    (-184.4306, 3.2308, (1.55032, 75.5)),  # 15
    (-55.0988, 1.5319, (1.68893, 31.16)),
    (-102.22, 0.1, None),
    (51.2965, 8.7496, (1.59282, 68.62)),
    (-65.7152, 1.8397, (1.76182, 26.61)),
    (83.9313, 12.9513, None),  # 20
    (115.5111, 7.0859, (1.95375, 32.32)),
    (-93.5426, 21.1712, None),
    (-41.0671, 1.5636, (1.48749, 70.24)),
    (-1241.5142, 0.92, None),
    (1931.9069, 2.9896, (1.883, 39.22)),  # 25
    (-413.8329, 19.8351, None),
    (INF, 3.2, (1.5168, 64.2)),
    (INF, 1.0148, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10139600B2/example-5")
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[25:-1])
)
print(json.dumps(out))
