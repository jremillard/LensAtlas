"""US10788653B2/example-2: telephoto lens, 11 elements, 48.503 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 48.503 / 2.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (25.47686, 4.092, (1.72551, 55.22)),  # 1
    (261.86195, 0.2, None),
    (19.99278, 2.292, (1.84399, 23.12)),
    (27.90409, 1.045, (1.54686, 53.35)),
    (11.34321, 5.271, None),  # 5
    (INF, 5.827, None),  # 6: stop
    (-13.79559, 1.317, (1.82324, 23.84)),
    (42.11701, 5.017, (1.497, 81.54)),
    (-22.86594, 2.875, None),
    (-74.51508, 2.908, (1.82996, 44.51)),  # 10
    (-23.92404, 0.2, None),
    (170.0904, 2.257, (1.76358, 51.64)),
    (-81.78636, 0.2, None),
    (41.09769, 3.049, (1.74595, 53.41)),
    (-103.05031, 1.675, None),  # 15
    (69.71212, 1.0, (1.85001, 37.48)),
    (13.28087, 4.388, None),
    (103.15745, 2.702, (1.85001, 22.5)),
    (-83.40264, 10.041, None),
    (-20.56924, 6.0, (1.83313, 44.69)),  # 20
    (-16.89828, 10.0, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 7.047, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10788653B2/example-2")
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
