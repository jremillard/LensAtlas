"""US11500184B2/example-1: camera lens, 11 elements, 35.019 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 35.019 / 1.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (100.0, 1.5, (1.48749, 70.24)),  # 1
    (27.08, 9.43, None),
    (28.57, 3.87, (2.001, 29.13)),
    (127.7, 0.2, None),
    (26.55, 5.01, (1.883, 40.8)),  # 5
    (-127.27, 1.35, (1.85896, 22.73)),
    (13.72, 0.2, None),
    (14.21, 2.32, (2.001, 29.13)),
    (18.36, 3.24, None),
    (INF, 8.58, None),  # 10: stop
    (-12.43, 1.3, (1.58313, 59.38)),
    (-17.95, 0.2, None),
    (-69.89, 5.35, (1.53775, 74.7)),
    (-10.61, 1.3, (1.6134, 44.27)),
    (-27.01, 0.2, None),  # 15
    (339.74, 1.3, (1.85896, 22.73)),
    (39.05, 6.51, (1.883, 39.22)),
    (-24.36, 5.09, None),
    (-47.28, 1.35, (1.48749, 70.24)),
    (83.33, 10.0, None),  # 20
    (INF, 2.8, (1.5168, 64.2)),
    (INF, 0.919, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    11: (-0.9, 2.2849194e-04, 1.8039575e-04, -1.1922059e-04, 7.120812e-05, -1.1375884e-05, -3.2893493e-06, 1.2723526e-06, 1.3543112e-07, -1.7452373e-07, 5.2693183e-08, -9.1339288e-09, 1.0214168e-09, -8.1757915e-11, 7.1153651e-12, -8.7328239e-13, 8.6127011e-14, -4.7011584e-15, 1.0531121e-16),
    12: (-0.9, 2.282312e-04, 2.7607701e-04, -2.611863e-04, 2.2412115e-04, -8.9844977e-05, 1.4167565e-05, 2.7262669e-06, -1.933013e-06, 4.8146815e-07, -7.7171885e-08, 1.1451196e-08, -1.9878477e-09, 3.1113347e-10, -3.3311514e-11, 2.1010719e-12, -5.9495564e-14, -4.1495099e-16, 4.7049942e-17),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11500184B2/example-1")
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
