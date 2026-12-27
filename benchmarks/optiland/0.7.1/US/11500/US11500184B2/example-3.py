"""US11500184B2/example-3: camera lens, 13 elements, 35.006 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 35.006 / 1.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (-510.4, 1.5, (1.48749, 70.24)),  # 1
    (35.93, 8.21, None),
    (-36.27, 5.05, (1.43875, 94.66)),
    (-21.54, 2.31, (1.881, 40.14)),
    (-28.34, 0.2, None),  # 5
    (29.26, 6.66, (1.7725, 49.6)),
    (-697.47, 0.2, None),
    (24.71, 7.83, (1.43875, 94.66)),
    (-53.16, 1.35, (1.60342, 38.03)),
    (17.17, 0.26, None),  # 10
    (18.11, 2.55, (1.881, 40.14)),
    (25.13, 3.19, None),
    (INF, 8.09, None),  # 13: stop
    (-10.96, 1.32, (1.51633, 64.06)),
    (-17.96, 0.34, None),  # 15
    (-32.27, 4.96, (1.43875, 94.66)),
    (-9.78, 1.0, (1.56732, 42.82)),
    (-18.48, 0.2, None),
    (59.22, 1.0, (1.84666, 23.78)),
    (25.79, 6.51, (1.83481, 42.72)),  # 20
    (-26.65, 2.71, None),
    (-26.64, 1.35, (1.48749, 70.24)),
    (83.33, 10.0, None),
    (INF, 2.8, (1.5168, 64.2)),
    (INF, 0.99, None),  # 25
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    14: (-0.9, -8.7852274e-04, 1.1830726e-03, -3.63943e-04, 3.9893378e-05, 2.214085e-05, -9.9364056e-06, 1.6184408e-06, -1.3589772e-07, 2.5454048e-08, -7.3451369e-09, 1.4333375e-09, -3.4127397e-10, 7.7083367e-11, -9.6610305e-12, 3.9788185e-13, 3.4611154e-14, -4.268374e-15, 1.2909334e-16),
    15: (-0.9, -8.7182795e-04, 1.287295e-03, -5.4177602e-04, 2.071241e-04, -5.4021371e-05, 3.9359201e-06, 4.3626073e-06, -2.5041055e-06, 7.5372037e-07, -1.5425259e-07, 2.4698095e-08, -3.5564611e-09, 4.6872863e-10, -4.8526561e-11, 3.2303315e-12, -1.0142566e-13, -5.7764462e-16, 8.920107e-17),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11500184B2/example-3")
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[22:-1])
)
print(json.dumps(out))
