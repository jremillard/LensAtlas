"""US9531942B2/example-2: camera lens, 11 elements, 56.64 mm, f/1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 56.64 / 1.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (103.83, 2.92, (1.48749, 70.2)),  # 1
    (283.14, 0.15, None),
    (32.69, 8.96, (1.497, 81.6)),
    (185.2, 0.15, None),
    (32.05, 4.63, (1.497, 81.6)),  # 5
    (58.77, 0.15, None),
    (28.79, 3.62, (1.883, 40.8)),
    (44.73, 1.31, (1.75211, 25.1)),
    (28.87, 2.93, None),
    (91.92, 1.3, (1.673, 38.2)),  # 10
    (16.39, 6.87, None),
    (INF, 11.73, None),  # 12: stop
    (-83.99, 1.5, (1.58313, 59.4)),
    (111.2, 0.39, None),
    (-193.97, 6.56, (2.001, 29.1)),  # 15
    (-14.5, 1.19, (1.8081, 22.8)),
    (30.28, 6.93, (2.001, 29.1)),
    (-48.15, 0.9, None),
    (293.18, 1.77, (1.48749, 70.2)),
    (-293.18, 10.0, None),  # 20
    (INF, 2.8, (1.5168, 64.2)),
    (INF, 5.500844, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    13: (-1.0, 4.2425135e-04, -6.3565111e-04, 1.5141534e-04, -1.4455559e-05, -4.3619452e-06, 1.1549048e-06, -8.1599752e-09, -2.0798418e-08, 1.889692e-09, -7.7225202e-11, -3.5276438e-12, 5.6690626e-12, -7.1519469e-13, -3.4765359e-14, 9.4964095e-15, -1.8369344e-16, -3.5656607e-17, 1.5813241e-18),
    14: (-1.0, 3.5009218e-04, -5.129442e-04, 1.1350612e-04, -1.0258738e-05, -3.6767854e-06, 1.2407439e-06, -8.9824466e-08, -1.9805153e-08, 4.6428446e-09, -2.0450947e-10, -4.8041079e-11, 6.9487352e-12, -5.5601733e-14, -5.2312392e-14, 3.3641782e-15, 6.5265536e-17, -1.2833826e-17, 3.4385836e-19),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9531942B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[19:-1])
)
print(json.dumps(out))
