"""US12791833B2/example-5: camera lens, 11 elements, 6.26 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 6.26 / 5.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.9692, 0.9998, (1.84666, 23.78)),  # 1
    (4.9528, 1.0469, None),
    (12.2218, 0.9998, (1.83481, 42.74)),
    (5.1113, 1.1612, None),
    (-33.9622, 1.0102, (1.497, 81.54)),  # 5
    (5.2598, 3.3392, (1.8919, 37.13)),
    (-15.629, 0.2901, None),
    (22.0313, 0.9999, (1.69895, 30.13)),
    (3.8168, 0.2557, None),
    (8.0629, 2.0573, (1.89286, 20.36)),  # 10
    (66.7109, 0.7931, None),
    (INF, 0.4999, None),  # 12: stop
    (16.2556, 2.9857, (1.804, 46.53)),
    (-5.8824, 0.9611, None),
    (-13.8293, 1.0, (1.85896, 22.73)),  # 15
    (6.7839, 0.3092, None),
    (9.9851, 5.7409, (1.497, 81.54)),
    (-4.3747, 0.7502, (1.89286, 20.36)),
    (-7.0771, 0.2327, None),
    (19.2912, 2.5013, (1.95906, 17.47)),  # 20
    (-75.3266, 1.0, None),
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 4.4554, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12791833B2/example-5")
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
