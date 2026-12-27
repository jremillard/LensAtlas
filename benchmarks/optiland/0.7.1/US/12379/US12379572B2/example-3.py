"""US12379572B2/example-3: telephoto lens, 17 elements, 389.546 mm, f/4.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 22
EPD = 389.546 / 4.13

ROWS = [  # radius, thickness, (index, Abbe number)
    (211.53862, 7.252, (1.48749, 70.44)),  # 1
    (INF, 62.259, None),
    (267.95082, 4.604, (1.48749, 70.39)),
    (INF, 41.063, None),
    (89.23689, 8.709, (1.4139, 100.82)),  # 5
    (-509.58801, 1.66, (1.7495, 35.33)),
    (281.07811, 12.551, None),
    (37.66525, 6.363, (1.437, 95.12)),
    (60.51525, 1.683, (1.65412, 39.68)),
    (35.33891, 9.162, None),  # 10
    (-307.46615, 1.642, (1.7888, 28.43)),
    (148.23359, 4.542, (1.92286, 20.88)),
    (14573.41616, 33.1, None),
    (68.61172, 3.608, (1.48749, 70.44)),
    (INF, 10.083, None),  # 15
    (76.92864, 2.678, (1.86966, 20.02)),
    (-1611.45996, 0.81, (1.7495, 35.33)),
    (37.09489, 12.725, None),
    (78.99797, 1.185, (1.92119, 23.96)),
    (35.62936, 2.65, (1.497, 81.61)),  # 20
    (165.61393, 1.575, None),
    (INF, 11.18, None),  # 22: stop
    (145.67577, 2.958, (1.80518, 25.46)),
    (-36.90503, 1.681, (1.8061, 40.73)),
    (50.7312, 1.86, None),  # 25
    (-100.21107, 1.0, (1.92286, 20.88)),
    (-338.45893, 28.009, None),
    (99.93459, 3.631, (1.8707, 40.73)),
    (-130.80965, 49.849, None),
    (INF, 2.85, (1.5168, 64.2)),  # 30
    (INF, 2.351, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12379572B2/example-3")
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[28:-1])
)
print(json.dumps(out))
