"""US12360339B2/embodiment-2: wide-angle lens, 9 elements, 14.28 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 14.28 / 2.91
HALF_FIELD = 51.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (25.173, 1.2, (1.59522, 67.7)),  # 1
    (9.96, 4.83, None),
    (22.509, 1.0, (1.497, 81.5)),
    (7.529, 1.81, None),
    (57.731, 1.65, (1.9165, 31.6)),  # 5
    (-98.374, 3.25, None),
    (INF, 1.8, None),  # 7: stop
    (64.342, 6.53, (1.883, 40.8)),
    (-7.326, 0.91, (2.00069, 25.5)),
    (-12.387, 3.52, None),  # 10
    (-19.745, 0.92, (1.69895, 30.1)),
    (23.747, 5.1, (1.497, 81.5)),
    (-27.013, 1.44, None),
    (-29.866, 2.1, (1.5311, 55.9)),
    (-17.802, 6.34, None),  # 15
    (-62.773, 4.14, (1.64, 60.1)),
    (-26.587, 10.97, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    14: (0.0, -2.738441e-05, -3.88135e-07, 2.67267e-08, -4.37155e-10, 2.30061e-12, -5.75662e-15),
    15: (0.0, 7.95764e-05, -3.58079e-07, 2.89945e-08, -3.41257e-10, 1.23584e-12, -2.30241e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12360339B2/embodiment-2")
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
