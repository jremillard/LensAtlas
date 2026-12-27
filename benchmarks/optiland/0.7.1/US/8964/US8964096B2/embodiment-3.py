"""US8964096B2/embodiment-3: camera lens, 8 elements, 50.3 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7  # not given in the patent
EPD = 50.3 / 1.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (61.064, 6.968, (1.7725, 49.6)),  # 1
    (514.332, 0.2, None),
    (32.939, 4.6, (1.910822, 35.2)),
    (45.0, 2.869, None),
    (85.312, 1.3, (1.62004, 36.3)),  # 5
    (21.512, 10.869, None),
    (INF, 9.0, None),  # 7: stop
    (-23.473, 3.213, (1.805181, 25.4)),
    (100.0, 6.804, (1.83045, 43.2)),
    (-38.225, 0.1, None),  # 10
    (59.513, 7.297, (1.861181, 39.6)),
    (-45.0, 1.924, (1.60342, 38)),
    (40.73, 1.856, None),
    (75.725, 6.0, (1.8042, 46.5)),
    (-62.169, 37.036964, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, 2.59e-06, 3.19e-10, -1.39e-12, 5.18e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8964096B2/embodiment-3")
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
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
