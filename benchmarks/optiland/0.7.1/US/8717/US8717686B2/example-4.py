"""US8717686B2/example-4: camera lens, 11 elements, 31 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 31 / 1.84
HALF_FIELD = 35.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (54.8755, 1.5, (1.7725, 49.61)),  # 1
    (24.347, 6.4422, None),
    (46.88, 1.5, (1.7725, 49.61)),
    (30.0, 0.1, (1.5205, 50.97)),
    (28.1565, 10.0, None),  # 5
    (39.4043, 6.0, (1.83481, 42.76)),
    (799.7751, 1.3, (1.51823, 58.82)),
    (50.6325, 11.3148, None),
    (34.7711, 5.7076, (1.804, 46.58)),
    (-127.3217, 4.2607, None),  # 10
    (INF, 1.8217, None),  # 11: stop
    (311.4924, 1.2, (1.58144, 40.98)),
    (50.7052, 5.0, None),
    (-23.2205, 1.4, (1.78472, 25.64)),
    (45.6877, 4.0, (1.59319, 67.9)),  # 15
    (-102.0531, 0.5, None),
    (224.5463, 3.3243, (1.7725, 49.62)),
    (-72.9478, 1.1, None),
    (-271.1411, 4.5, (1.804, 46.6)),
    (-28.5408, 40.081081, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -3.78292e-06, -3.64587e-09, -1.01198e-11, 3.37967e-15),
    18: (0.0, 1.43983e-05, 6.14666e-11, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8717686B2/example-4")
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
