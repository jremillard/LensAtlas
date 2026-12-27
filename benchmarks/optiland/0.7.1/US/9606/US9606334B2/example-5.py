"""US9606334B2/example-5: wide-angle lens, 7 elements, 2.302 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 2.302 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.4935, 1.0, (1.50956, 56.5)),  # 1
    (2.764, 1.3, None),
    (9.4935, 1.0, (1.50956, 56.5)),
    (2.764, 1.3, None),
    (-10.3061, 2.5, (1.50596, 56.5)),  # 5
    (-8.0, 0.45, None),
    (3.3037, 0.75, (1.8, 29.9)),
    (2.6351, 0.4, None),
    (4.4585, 2.5, (1.50956, 56.5)),
    (-4.0654, 0.1, None),  # 10
    (INF, 0.92, None),  # 11: stop
    (8.146, 2.3, (1.804, 46.6)),
    (-3.4346, 0.18, None),
    (-2.9953, 1.0, (1.92286, 18.9)),
    (-15.7174, 0.2, None),  # 15
    (INF, 0.3, (1.51633, 64.1)),
    (INF, 1.73, None),
    (INF, 0.5, (1.51633, 64.1)),
    (INF, 0.307, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 2.20608e-04, 4.23305e-08, 1.00712e-12, 1.81576e-17, 2.93434e-22),
    4: (0.0, 2.20608e-04, 4.23305e-08, 1.00712e-12, 1.81576e-17, 2.93434e-22),
    9: (0.0, -3.10808e-03, 6.03229e-09, 2.16407e-13, 1.59861e-18, 0.0),
    10: (0.0, -4.06696e-04, 5.63126e-08, 3.87544e-13, 1.67366e-18, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9606334B2/example-5")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [0.0, *terms],  # starts with r^2
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
print(json.dumps(out))
