"""US9904040B2/example-2: telephoto lens, 11 elements, 87.029 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 87.029 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (161.39134, 4.2, (1.51633, 64.14)),  # 1
    (18334.01582, 1.5, None),
    (79.87877, 8.0, (1.497, 81.61)),
    (-334.84103, 0.15, None),
    (53.69107, 7.26, (1.53775, 74.7)),  # 5
    (-181.44026, 3.0, (1.738, 32.26)),
    (104.94116, 10.0, None),
    (INF, 4.0, None),  # 8: stop
    (-93.44318, 2.86, (1.92286, 20.88)),
    (-55.16805, 1.5, (1.59522, 67.73)),  # 10
    (39.06673, 19.25, None),
    (693.40515, 4.0, (1.53775, 74.7)),
    (-59.94664, 3.0, None),
    (72.0074, 10.01, (1.804, 46.58)),
    (-41.87081, 1.35, (1.6727, 32.1)),  # 15
    (30.01643, 6.349, None),
    (36.10244, 7.2, (1.804, 46.58)),
    (-2613.83832, 7.038, None),
    (195.53579, 1.35, (1.51633, 64.14)),
    (39.48731, 18.0, None),  # 20
    (INF, 2.85, (1.51633, 64.14)),
    (INF, 2.009278, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9904040B2/example-2")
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[19:-1])
)
print(json.dumps(out))
