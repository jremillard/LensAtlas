"""US9952405B2/example-7: camera lens, 9 elements, 65.35 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 65.35 / 2.91

ROWS = [  # radius, thickness, (index, Abbe number)
    (31.9198, 3.55, (1.883, 40.76)),  # 1
    (72.972, 0.2087, None),
    (25.0232, 5.44, (1.48749, 70.24)),
    (359.6764, 0.039, None),
    (258.2155, 1.88, (1.60342, 38.03)),  # 5
    (16.5719, 9.62, None),
    (INF, 7.83, None),  # 7: stop
    (-20.2655, 2.52, (1.72825, 28.46)),
    (-108.0074, 5.44, (1.7859, 44.2)),
    (-33.1607, 0.118, None),  # 10
    (-576.0779, 5.44, (1.7432, 49.34)),
    (-38.002, 2.0, None),
    (1014.2223, 5.02, (1.6968, 55.53)),
    (-52.2767, 3.78, (1.60342, 38.03)),
    (-95.711, 5.44, None),  # 15
    (-56.8129, 2.51, (1.51633, 64.14)),
    (-448.9119, 28.0, None),
    (INF, 3.0, (1.5168, 64.2)),
    (INF, 1.9398, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9952405B2/example-7")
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[16:-1])
)
print(json.dumps(out))
