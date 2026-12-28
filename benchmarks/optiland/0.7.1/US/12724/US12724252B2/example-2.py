"""US12724252B2/example-2: wide-angle lens, 9 elements, 18.4 mm, f/5.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 18.4 / 5.71
HALF_FIELD = 49.48

ROWS = [  # radius, thickness, (index, Abbe number)
    (-129.182, 1.0, (1.741, 52.76)),  # 1
    (9.532, 0.05, (1.56093, 36.64)),
    (6.858, 2.538, None),
    (13.334, 2.3, (1.90265, 35.72)),
    (47.321, 8.735, None),  # 5
    (INF, 1.0, None),
    (INF, 0.7, None),  # 7: stop
    (6.988, 2.376, (1.496997, 81.61)),
    (-53.107, 0.374, None),
    (15.475, 1.767, (1.531131, 55.75)),  # 10
    (16.211, 0.69, None),
    (-29.593, 2.194, (1.496997, 81.61)),
    (-6.685, 0.9, (1.882023, 37.22)),
    (-20.145, 7.509, None),
    (-10.562, 1.2, (1.882023, 37.22)),  # 15
    (-14.452, 4.438, None),
    (113.759, 3.01, (1.95375, 32.33)),
    (-168.33, 8.57485, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.519, -1.0183e-04, -1.2459e-06, 3.6115e-09, -1.9727e-10),
    10: (0.0, -3.4705e-04, 1.3896e-06, -2.7121e-08, 2.489e-08),
    11: (0.0, -6.4815e-04, -6.7139e-06, 9.0303e-08, 5.7656e-08),
    14: (0.0, 5.7814e-04, 1.3551e-05, 2.3393e-07, -5.2514e-09),
    15: (-0.259, 3.4284e-04, -2.9692e-06, 9.9964e-09, -1.3394e-10),
    16: (0.217, 3.4208e-04, -2.1674e-06, 1.438e-09, 2.002e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12724252B2/example-2")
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
