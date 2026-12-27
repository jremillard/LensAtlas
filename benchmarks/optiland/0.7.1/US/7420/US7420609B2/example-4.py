"""US7420609B2/example-4: miniature camera lens, 3 elements, 5.42 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.42 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.432, 1.25, (1.58913, 61.2)),  # 1
    (4.926, 0.52, None),
    (INF, 0.75, None),  # 3: stop
    (-2.249, 2.0, (1.5318, 56)),
    (-1.234, 0.1, None),  # 5
    (7.304, 0.85, (1.607, 27)),
    (1.966, 0.74, None),
    (INF, 0.3, (1.51633, 64.1)),
    (INF, 0.2, None),
    (INF, 0.3, (1.51633, 64.1)),  # 10
    (INF, 1.007897, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.67389, -4.8201e-04, -1.1992e-04, 6.5589e-05, -3.2615e-05, 5.2656e-06),
    2: (8.4919, 7.0383e-03, -4.8649e-03, 4.6758e-03, -1.0594e-03, 0.0),
    4: (2.23973, -3.2319e-03, -2.5449e-02, 1.18e-02, 8.6429e-03, 0.0),
    5: (-3.1315, -7.734e-02, 2.1864e-02, -7.0491e-03, 1.072e-03, -4.7128e-05),
    6: (2.60826, -3.4144e-02, 5.866e-03, -4.5776e-04, 1.2489e-05, -1.0462e-06),
    7: (-9.48188, -2.3816e-02, 2.9913e-03, -2.4494e-04, 1.285e-05, -6.9757e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7420609B2/example-4")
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
