"""US12455430B2/example-22: camera lens, 10 elements, 51.5 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 51.5 / 1.85
HALF_FIELD = 22.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (-47.35217, 2.5, (1.6727, 32.2)),  # 1
    (94.4797, 3.5, (1.94595, 18)),
    (340.13397, 3.236, None),
    (-287.21979, 5.0, (1.72916, 54.6)),
    (-56.3493, 0.1, None),  # 5
    (35.86692, 6.0, (1.804, 46.6)),
    (-2318.4351, 0.2, None),
    (45.6733, 7.0, (1.59319, 67.9)),
    (-80.81919, 1.5, (1.64769, 33.7)),
    (23.62983, 4.933, None),  # 10
    (INF, 12.719, None),  # 11: stop
    (INF, 3.0, None),
    (-19.53832, 1.1, (1.7552, 27.6)),
    (-43.1821, 1.5, None),
    (190.26772, 7.0, (1.75501, 51.2)),  # 15
    (-24.77289, 2.111, None),
    (-104.87147, 2.5, (1.94595, 18)),
    (-78.84438, 14.09, None),
    (-38.56539, 1.9, (1.64769, 33.7)),
    (-200.67448, 7.0, None),  # 20
    (INF, 1.6, (1.5168, 64.1)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.58615e-06, -8.54477e-10, -4.09102e-13, 5.85218e-16),
    15: (0.0, 4.66858e-07, -2.10629e-08, 1.67228e-10, -2.90665e-13),
    16: (0.0, 8.47233e-06, 2.18602e-10, 2.67616e-11, 1.23427e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12455430B2/example-22")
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
# From surface 20, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[19:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
