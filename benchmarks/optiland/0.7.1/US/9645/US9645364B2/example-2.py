"""US9645364B2/example-2: wide-angle lens, 11 elements, 1 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 1 / 2.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.1047, 0.7055, (1.90366, 31.31)),  # 1
    (3.4197, 1.3197, None),
    (9.2525, 0.2864, (1.85026, 32.27)),
    (2.3784, 1.5137, None),
    (-8.5657, 0.2863, (1.618, 63.33)),  # 5
    (4.061, 0.5243, None),
    (22.9665, 0.9248, (1.51633, 64.14)),
    (11.2072, 0.9183, (1.84666, 23.78)),
    (-11.0359, 0.0358, None),
    (6.9645, 1.0738, (1.834, 37.16)),  # 10
    (-6.9645, 0.7224, None),
    (-6.1731, 0.2882, (1.7725, 49.6)),
    (79.6172, 0.8616, None),
    (INF, 0.0577, None),  # 14: stop
    (8.68, 1.0751, (1.437, 95.1)),  # 15
    (-1.164, 0.5369, (1.84666, 23.78)),
    (-1.8402, 0.0716, None),
    (4.0571, 1.0204, (1.84666, 23.78)),
    (1.72, 1.0738, (1.618, 63.33)),
    (-17.9633, 0.179, None),  # 20
    (INF, 0.5369, (1.5168, 64.2)),
    (INF, 1.7307, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9645364B2/example-2")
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
