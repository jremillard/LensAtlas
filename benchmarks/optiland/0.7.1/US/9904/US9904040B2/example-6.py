"""US9904040B2/example-6: telephoto lens, 11 elements, 87.463 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 87.463 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (134.54219, 4.55, (1.51633, 64.14)),  # 1
    (-308.4824, 0.52, None),
    (57.11452, 6.05, (1.497, 81.61)),
    (INF, 0.18, None),
    (54.95203, 7.01, (1.59522, 67.73)),  # 5
    (-138.92, 3.0, (1.7495, 35.33)),
    (65.12954, 6.029, None),
    (INF, 0.2, (1.53, 56)),
    (INF, 1.821, None),
    (INF, 4.6, None),  # 10: stop
    (-99.96703, 2.61, (1.92286, 18.9)),
    (-53.995, 1.49, (1.63854, 55.38)),
    (38.38332, 18.753, None),
    (-299.93361, 2.8, (1.59522, 67.73)),
    (-65.51447, 0.25, None),  # 15
    (65.03027, 6.51, (1.83481, 42.72)),
    (-43.003, 1.35, (1.6727, 32.1)),
    (33.7544, 9.18, None),
    (39.82254, 6.4, (1.713, 53.87)),
    (-107.03524, 5.75, None),  # 20
    (-75.1706, 1.35, (1.51742, 52.43)),
    (75.1706, 20.784, None),
    (INF, 2.85, (1.51633, 64.14)),
    (INF, 2.117049, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9904040B2/example-6")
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
