"""US9423592B2/example-4: telephoto lens, 12 elements, 100 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 100 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (57.1746, 9.42, (1.58913, 61.14)),  # 1
    (-457.7296, 1.09, None),
    (50.8196, 9.15, (1.497, 81.54)),
    (-155.1633, 2.23, (1.72916, 54.68)),
    (96.4373, 2.25, None),  # 5
    (287.2067, 2.24, (1.51742, 52.15)),
    (24.2107, 8.42, (1.497, 81.54)),
    (122.6312, 0.07, None),
    (30.9571, 2.23, (1.51742, 52.15)),
    (22.3594, 7.48, None),  # 10
    (INF, 5.89, None),  # 11: stop
    (-44.1057, 2.24, (1.48749, 70.45)),
    (18.6887, 8.99, (1.497, 81.54)),
    (-66.0952, 0.07, None),
    (71.8082, 10.47, (1.58913, 61.14)),  # 15
    (-105.322, 2.97, None),
    (33.8537, 3.71, (1.92286, 20.88)),
    (20.4058, 4.47, None),
    (-43.7766, 1.48, (1.43875, 94.93)),
    (35.5191, 3.37, None),  # 20
    (35.512, 4.1, (1.8044, 39.59)),
    (-105.6842, 21.13, None),
    (INF, 1.71, (1.51633, 64.14)),
    (INF, 3.67, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9423592B2/example-4")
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
