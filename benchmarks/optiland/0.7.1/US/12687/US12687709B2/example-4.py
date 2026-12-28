"""US12687709B2/example-4: camera lens, 16 elements, 91.8 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 91.8 / 2.85
HALF_FIELD = 13.43

ROWS = [  # radius, thickness, (index, Abbe number)
    (408.2969, 3.38, (1.83481, 42.73)),  # 1
    (-272.198, 0.2, None),
    (88.8401, 1.2, (1.85451, 25.15)),
    (40.6806, 7.283, (1.59319, 67.9)),
    (-2294.7045, 0.2, None),  # 5
    (44.6204, 4.666, (1.59319, 67.9)),
    (181.6868, 2.004, None),
    (-474.3707, 1.1, (1.5186, 69.89)),
    (37.2782, 2.943, None),
    (257.8909, 1.1, (1.72047, 34.71)),  # 10
    (35.7865, 2.739, (1.94594, 17.98)),
    (67.2338, 22.744, None),
    (INF, 23.943, None),  # 13: stop
    (80.296, 2.599, (1.85225, 41.93)),
    (-261.2143, 0.2, None),  # 15
    (103.5562, 1.127, (1.85451, 25.15)),
    (33.2058, 5.48, (1.59319, 67.9)),
    (-115.1949, 2.371, None),
    (-489.7555, 1.182, (1.90412, 28.78)),
    (84.0357, 2.0, None),  # 20
    (1584.8325, 1.1, (1.5186, 69.89)),
    (30.4557, 3.319, (1.94594, 17.98)),
    (42.4678, 3.0, None),
    (50.1735, 1.1, (2.00069, 25.46)),
    (29.4301, 7.673, (1.81892, 43.48)),  # 25
    (-234.4595, 24.209, None),
    (-20.3038, 1.5, (1.5168, 64.13)),
    (-38.3517, 13.941924, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -1.39939e-07, -9.81797e-11, -3.74424e-13, 1.22198e-15, -1.9326e-18),
    27: (0.0, 1.58902e-05, 1.67973e-08, 2.63185e-11, -9.61351e-14, 5.6942e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12687709B2/example-4")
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
