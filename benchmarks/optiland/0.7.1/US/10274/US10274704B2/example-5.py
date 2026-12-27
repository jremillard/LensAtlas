"""US10274704B2/example-5: camera lens, 13 elements, 112.52 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 112.52 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (142.9591, 3.7479, (1.902, 25.26)),  # 1
    (760.5207, 0.0964, None),
    (61.8323, 8.6559, (1.59522, 67.73)),
    (-361.3655, 1.9419, (1.66998, 39.27)),
    (63.4768, 4.2987, (1.883, 40.76)),  # 5
    (150.7495, 1.1994, None),
    (245.7159, 1.7872, (1.6668, 33.05)),
    (35.2319, 9.0394, (1.53775, 74.7)),
    (579.1724, 8.6944, None),
    (INF, 4.3466, None),  # 10: stop
    (-248.4832, 3.0912, (1.95906, 17.47)),
    (-68.2, 1.314, (1.79952, 42.22)),
    (50.5647, 19.9748, None),
    (636.5031, 3.8644, (1.53775, 74.7)),
    (-77.7425, 0.048, None),  # 15
    (68.9992, 9.0855, (1.618, 63.33)),
    (-41.8764, 2.415, (1.78472, 25.68)),
    (102.7659, 12.4147, None),
    (145.6695, 7.4869, (2.001, 29.13)),
    (-70.9468, 9.6024, None),  # 20
    (-54.342, 1.4004, (1.51633, 64.06)),
    (82.3881, 28.0562, None),
    (INF, 3.2, (1.5168, 64.2)),
    (INF, 1.0158, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10274704B2/example-5")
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
