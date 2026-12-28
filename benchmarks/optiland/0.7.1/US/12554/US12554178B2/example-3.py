"""US12554178B2/example-3: telephoto lens, 17 elements, 193.86 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 193.86 / 2.88
HALF_FIELD = 6.37

ROWS = [  # radius, thickness, (index, Abbe number)
    (248.262, 3.7, (1.48749, 70.2)),  # 1
    (1040.268, 0.16, None),
    (89.135, 9.61, (1.497, 81.5)),
    (-466.47, 0.16, None),
    (76.591, 10.21, (1.497, 81.5)),  # 5
    (-256.118, 5.43, (1.77633, 50)),
    (161.387, 23.04, None),
    (46.441, 1.97, (1.87912, 39.4)),
    (29.971, 7.12, (1.49626, 82.2)),
    (256.375, 2.53, None),  # 10
    (INF, 2.88, None),  # 11: stop
    (5386.597, 1.77, (1.84051, 31.4)),
    (40.149, 3.39, None),
    (-179.195, 1.77, (1.85486, 41.9)),
    (43.546, 4.34, (1.91994, 19)),  # 15
    (3763.832, 15.23, None),
    (169.526, 7.19, (1.92302, 18.9)),
    (68.493, 1.91, None),
    (62.961, 6.27, (1.58313, 59.4)),
    (-57.081, 1.87, None),  # 20
    (40.089, 5.73, (1.497, 81.5)),
    (-65.762, 1.72, None),
    (-96.55, 1.81, (1.58313, 59.4)),
    (32.706, 6.19, None),
    (-53.257, 1.99, (1.49691, 81.7)),  # 25
    (80.104, 2.95, None),
    (273.792, 10.01, (1.56045, 44.6)),
    (-33.197, 6.36, None),
    (-31.476, 2.0, (1.4967, 81.9)),
    (103.437, 0.13, None),  # 30
    (45.287, 6.83, (1.51332, 56.3)),
    (-275.551, 26.48, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, 3.6569e-06, -4.0139e-09, 3.99705e-12, -3.36245e-16),
    21: (0.0, 1.2301e-06, 1.30868e-08, -8.01089e-11, 2.13661e-13),
    22: (0.0, 6.54254e-07, 1.19822e-08, -6.86727e-11, 1.78656e-13),
    24: (0.0, -1.78967e-06, 1.24701e-08, -4.27471e-11, 9.31861e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12554178B2/example-3")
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
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
