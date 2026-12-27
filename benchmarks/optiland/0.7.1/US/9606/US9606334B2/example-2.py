"""US9606334B2/example-2: wide-angle lens, 6 elements, 2.417 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.417 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (70.1237, 1.0, (1.5345, 55.7)),  # 1
    (2.972, 1.3, None),
    (29.5659, 1.0, (1.5345, 55.7)),
    (2.972, 1.3, None),
    (5.3181, 2.5, (1.5345, 55.7)),  # 5
    (34.6823, 0.65, None),
    (INF, 0.1, None),  # 7: stop
    (6.6676, 2.87, (1.5345, 55.7)),
    (-4.5949, 1.02, None),
    (7.1855, 2.3, (1.72916, 54.7)),  # 10
    (-4.0949, 0.18, None),
    (-3.71, 1.0, (1.94595, 18)),
    (-24.4356, 0.2, None),
    (INF, 0.3, (1.51633, 64.1)),
    (INF, 1.73, None),  # 15
    (INF, 0.5, (1.51633, 64.1)),
    (INF, 0.588, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 4.38109e-04, -6.20222e-08, -1.28599e-12, -2.26229e-17, 0.0),
    4: (0.0, 2.1065e-04, 7.56154e-08, 1.35389e-12, 2.105e-17, 2.4435e-22),
    8: (0.0, -2.09807e-03, -1.03999e-07, -1.02744e-12, -8.00465e-18, 0.0),
    9: (0.0, 1.94089e-03, 1.15053e-07, 1.35726e-12, 1.25006e-17, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9606334B2/example-2")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
