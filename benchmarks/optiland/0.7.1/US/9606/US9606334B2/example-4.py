"""US9606334B2/example-4: wide-angle lens, 7 elements, 2.397 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.397 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.2667, 0.75, (1.5345, 55.7)),  # 1
    (2.8419, 1.3, None),
    (14.4549, 1.0, (1.5345, 55.7)),
    (2.419, 1.2, None),
    (31.3361, 2.5, (1.5345, 55.7)),  # 5
    (-9.8855, 0.17, None),
    (INF, 0.28, None),  # 7: stop
    (4.3648, 0.75, (1.85026, 32.3)),
    (3.0157, 0.2, None),
    (3.9751, 2.7, (1.5345, 55.7)),  # 10
    (-3.7399, 1.02, None),
    (5.2671, 2.38, (1.618, 63.4)),
    (-3.7569, 0.1, None),
    (-3.4754, 1.19, (1.92286, 20.9)),
    (-43.934, 0.2, None),  # 15
    (INF, 0.3, (1.51633, 64.1)),
    (INF, 1.73, None),
    (INF, 0.5, (1.51633, 64.1)),
    (INF, 0.092, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.52451e-06, 1.72383e-08, 4.92897e-13, 1.0585e-17),
    4: (0.0, 2.75594e-04, -5.18352e-10, -2.41649e-14, -3.6333e-19),
    10: (0.0, 6.68242e-04, -8.64328e-09, -6.21435e-14, -2.24531e-19),
    11: (0.0, 9.57207e-04, -6.00869e-09, 2.12425e-14, 5.3343e-19),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9606334B2/example-4")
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
