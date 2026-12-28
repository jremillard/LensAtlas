"""US12461350B2/example-2: camera lens, 15 elements, 51.6 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 51.6 / 1.24
HALF_FIELD = 22.583

ROWS = [  # radius, thickness, (index, Abbe number)
    (61.8623, 5.211, (2.001, 29.13)),  # 1
    (138.271, 1.8, (1.55298, 55.07)),
    (35.2147, 14.204, None),
    (-56.4164, 1.8, (1.64769, 33.72)),
    (42.2627, 9.885, (1.63714, 56.86)),  # 5
    (-269.5616, 0.5, None),
    (69.2733, 9.599, (1.95375, 32.32)),
    (-96.1459, 0.5, None),
    (133.428, 8.609, (1.59319, 67.9)),
    (-53.5018, 1.8, (1.64769, 33.72)),  # 10
    (58.9696, 6.145, None),
    (INF, 11.577, None),  # 12: stop
    (-37.1909, 1.8, (1.673, 38.26)),
    (39.918, 10.952, (1.59319, 67.9)),
    (-61.784, 0.5, None),  # 15
    (123.2846, 5.659, (1.618, 63.34)),
    (-134.7233, 0.5, None),
    (65.627, 8.008, (1.95375, 32.32)),
    (-76.1216, 0.502, None),
    (-335.5834, 4.088, (1.59319, 67.9)),  # 20
    (-70.6496, 1.8, (1.6727, 32.18)),
    (38.455, 4.442, None),
    (140.9519, 6.914, (2.001, 29.13)),
    (-53.718, 10.0, (1.80301, 25.53)),
    (100.0, 17.712249, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 1.16792e-06, -2.18663e-10, -1.78234e-14, 4.83434e-17, 0.0),
    19: (0.0, 2.78589e-06, -1.06124e-09, 2.54341e-14, 3.50151e-16, 0.0),
    25: (0.0, 2.6143e-06, 3.09967e-10, 1.07675e-11, -2.35294e-14, 2.6436e-17),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12461350B2/example-2")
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
