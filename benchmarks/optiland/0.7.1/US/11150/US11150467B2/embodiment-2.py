"""US11150467B2/embodiment-2: wide-angle lens, 7 elements, 8.05 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 8.05 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (49.348, 2.2, (1.7725, 49.6)),  # 1
    (11.602, 8.36, None),
    (16.043, 1.5, (1.59522, 67.74)),
    (8.639, 8.43, None),
    (-127.111, 7.34, (1.85025, 30.05)),  # 5
    (-32.443, 4.0, None),
    (INF, 4.0, None),  # 7: stop
    (-37.935, 5.08, (1.4971, 81.56)),
    (-9.832, 1.12, None),
    (12.99, 1.5, (1.85025, 30.05)),  # 10
    (10.208, 7.08, (1.437, 95.1)),
    (-11.612, 1.5, (2.001, 29.13)),
    (-37.657, 14.46, None),
    (INF, 1.5, (1.51633, 64.14)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    8: (62.5847, -1.19636e-04, -1.68125e-06, 0.0),
    9: (1.14514, 6.06644e-05, -4.08608e-08, 2.18193e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11150467B2/embodiment-2")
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
