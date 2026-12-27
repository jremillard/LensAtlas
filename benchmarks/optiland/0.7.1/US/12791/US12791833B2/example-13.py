"""US12791833B2/example-13: camera lens, 11 elements, 8.22 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 8.22 / 5.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.4112, 1.6644, (1.89286, 20.36)),  # 1
    (5.6664, 2.042, None),
    (33.4153, 0.9999, (1.90366, 31.34)),
    (8.3568, 1.2281, None),
    (-51.5641, 1.745, (1.618, 63.32)),  # 5
    (6.8569, 4.0666, (1.804, 46.53)),
    (-14.6457, 1.2485, None),
    (9.9604, 0.9998, (1.497, 81.54)),
    (4.1088, 0.8001, None),
    (6.7383, 3.69, (1.71736, 29.52)),  # 10
    (9.3501, 0.7297, None),
    (INF, 0.4998, None),  # 12: stop
    (INF, 2.478, (1.755, 52.32)),
    (-6.7509, 2.3537, None),
    (INF, 0.9998, (1.80518, 25.42)),  # 15
    (9.7538, 0.7998, None),
    (12.8123, 4.349, (1.497, 81.54)),
    (-7.0746, 0.7498, (1.80518, 25.42)),
    (-11.2523, 2.1126, None),
    (INF, 2.4107, (1.62041, 60.29)),  # 20
    (-22.6096, 4.0, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 2.0, None),
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 0.3786, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12791833B2/example-13")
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[20:-1])
)
print(json.dumps(out))
