"""US9494770B2/example-3: wide-angle lens, 8 elements, 4.99 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 4.99 / 1.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (17.4933, 1.2, (1.497, 81.54)),  # 1
    (7.716, 1.43, None),
    (6.9186, 2.84, (1.84666, 23.88)),
    (5.3815, 4.67, None),
    (421.8504, 4.05, (1.51742, 52.43)),  # 5
    (6.2057, 1.42, None),
    (13.0509, 3.0, (1.84666, 23.88)),
    (-24.3056, 1.11, None),
    (INF, 0.8, None),  # 9: stop
    (28.2334, 2.32, (1.804, 46.58)),  # 10
    (-4.3799, 0.3, (1.84666, 23.88)),
    (14.6644, 1.38, None),
    (-130.6139, 1.92, (1.83481, 42.73)),
    (-9.3501, 0.8, None),
    (12.5845, 4.0, (1.83481, 42.73)),  # 15
    (-54.7538, 0.67, None),
    (INF, 1.06, (1.51633, 64.14)),
    (INF, 4.52, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9494770B2/example-3")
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[15:-1])
)
print(json.dumps(out))
