"""US9116330B2/embodiment-2: wide-angle lens, 6 elements, 2.75 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.75 / 2.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (19.846, 0.6, (1.6968, 55.5)),  # 1
    (4.609, 1.91, None),
    (16.69, 0.5, (1.72, 50.2)),
    (3.743, 3.24, None),
    (34.095, 1.0, (1.804, 46.6)),  # 5
    (-11.487, 1.1, None),
    (INF, 2.33, None),  # 7: stop
    (40.117, 2.83, (1.55332, 71.7)),
    (-4.3, 0.4, None),
    (9.893, 4.34, (1.59522, 67.7)),  # 10
    (-4.28, 1.64, (1.92286, 18.9)),
    (-84.663, 0.97, None),
    (INF, 1.3, (1.51633, 64.1)),
    (INF, 1.031795, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -3.20074e-03, -1.5145e-05, -4.26332e-05, -1.1092e-06),
    9: (0.175006, 2.7422e-04, -8.78096e-05, 8.80016e-06, -1.50273e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9116330B2/embodiment-2")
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[11:-1])
)
print(json.dumps(out))
