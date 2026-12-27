"""US11500184B2/example-2: camera lens, 11 elements, 34.989 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 34.989 / 1.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (100.0, 1.5, (1.48749, 70.24)),  # 1
    (28.63, 16.1, None),
    (25.51, 5.53, (1.883, 40.8)),
    (452.6, 0.2, None),
    (33.81, 5.58, (1.497, 81.61)),  # 5
    (-56.92, 1.35, (1.69895, 30.13)),
    (13.94, 0.37, None),
    (14.99, 2.92, (1.91082, 35.25)),
    (23.8, 3.42, None),
    (INF, 8.17, None),  # 10: stop
    (-12.53, 1.3, (1.51633, 64.06)),
    (-20.85, 0.2, None),
    (-50.14, 4.51, (1.497, 81.61)),
    (-11.13, 1.3, (1.59551, 39.24)),
    (-24.85, 0.2, None),  # 15
    (96.7, 1.3, (1.85896, 22.73)),
    (31.98, 6.33, (1.883, 40.76)),
    (-25.58, 4.57, None),
    (-34.58, 1.35, (1.48749, 70.24)),
    (83.33, 10.0, None),  # 20
    (INF, 2.8, (1.5168, 64.2)),
    (INF, 1.069, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    11: (-0.9, -5.25501e-04, 9.502263e-04, -4.7739023e-04, 9.4362708e-05, 2.5590244e-05, -1.5113692e-05, 1.9361473e-06, 1.1497364e-07, -8.4504542e-09, -1.31569e-08, 2.6124503e-09, -2.6930153e-10, 5.2623568e-11, -9.3872515e-12, 6.1024759e-13, 2.6516786e-14, -5.1069737e-15, 1.7710155e-16),
    12: (-0.9, -2.9084148e-04, 6.8918858e-04, -4.0476077e-04, 2.217865e-04, -7.1826126e-05, 7.0734762e-06, 4.9660214e-06, -2.7827653e-06, 7.6816219e-07, -1.4786756e-07, 2.4223614e-08, -3.7505651e-09, 5.0165999e-10, -4.9244131e-11, 3.077224e-12, -9.9066089e-14, 4.5997054e-16, 4.0855602e-17),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11500184B2/example-2")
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
