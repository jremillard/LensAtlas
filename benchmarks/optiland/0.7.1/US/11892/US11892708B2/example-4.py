"""US11892708B2/example-4: wide-angle lens, 11 elements, 4.89 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 4.89 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (32.204, 1.75, (2.001, 29.1)),  # 1
    (10.624, 7.72, None),
    (24.232, 0.95, (2.001, 29.1)),
    (12.748, 6.79, None),
    (-12.957, 0.95, (1.854, 40.4)),  # 5
    (278.285, 2.15, None),
    (-48.376, 4.1, (2.001, 29.1)),
    (-14.676, 6.9, None),
    (INF, 13.0, (1.51633, 64.1)),
    (INF, 1.5, None),  # 10
    (INF, 1.5, None),  # 11: stop
    (44.079, 0.7, (1.83481, 42.7)),
    (13.067, 3.8, (1.54072, 47.2)),
    (-17.531, 3.25, None),
    (INF, 12.0, (1.51633, 64.1)),  # 15
    (INF, 1.5, None),
    (33.445, 3.77, (1.497, 81.5)),
    (-12.867, 0.85, (1.804, 46.6)),
    (-34.227, 0.0, None),
    (27.869, 4.13, (1.497, 81.5)),  # 20
    (-22.81, 0.3, None),
    (148.722, 0.75, (1.95375, 32.3)),
    (10.283, 6.47, (1.497, 81.5)),
    (-27.769, 13.51, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 3.25358e-05, 2.20598e-07, -6.10712e-09, 3.74834e-11, -7.69846e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11892708B2/example-4")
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
