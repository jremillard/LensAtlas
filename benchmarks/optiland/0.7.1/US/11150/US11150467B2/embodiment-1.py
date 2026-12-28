"""US11150467B2/embodiment-1: wide-angle lens, 7 elements, 8.1 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 8.1 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (48.855, 2.2, (1.76385, 48.49)),  # 1
    (11.031, 8.0, None),
    (13.33, 1.5, (1.53775, 74.7)),
    (8.15, 7.29, None),
    (-48.351, 6.58, (1.85025, 30.05)),  # 5
    (-26.933, 4.0, None),
    (INF, 4.0, None),  # 7: stop
    (-38.065, 5.26, (1.4971, 81.56)),
    (-9.535, 1.12, None),
    (12.869, 1.5, (1.85025, 30.05)),  # 10
    (9.695, 9.98, (1.437, 95.1)),
    (-12.615, 1.5, (2.0509, 26.94)),
    (-38.769, 11.72, None),
    (INF, 1.5, (1.51633, 64.14)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    8: (62.4411, -1.54425e-04, -3.30729e-06, 0.0),
    9: (0.925963, 4.6588e-05, -1.63395e-08, 4.39179e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11150467B2/embodiment-1")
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
