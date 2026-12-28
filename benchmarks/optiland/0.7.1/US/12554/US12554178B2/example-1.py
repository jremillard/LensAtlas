"""US12554178B2/example-1: telephoto lens, 18 elements, 179.88 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 179.88 / 3.6
HALF_FIELD = 6.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (174.719, 4.93, (1.48749, 70.2)),  # 1
    (-267.02, 2.0, None),
    (80.513, 4.62, (1.49684, 81.7)),
    (285.557, 5.29, None),
    (50.471, 7.23, (1.49629, 82)),  # 5
    (-511.388, 1.93, (1.70967, 56.3)),
    (41.048, 45.15, None),
    (41.7, 4.87, (1.49619, 82)),
    (-6326.86, 0.2, None),
    (68.544, 1.42, (1.77124, 50.5)),  # 10
    (27.709, 5.2, (1.49599, 82.1)),
    (-888.343, 2.82, None),
    (INF, 3.31, None),  # 13: stop
    (-119.115, 1.72, (1.81505, 46.8)),
    (44.102, 2.36, None),  # 15
    (-85.452, 1.75, (1.81509, 46.8)),
    (54.42, 3.23, (1.90264, 19.5)),
    (-416.345, 11.4, None),
    (112.731, 1.87, (1.9233, 18.9)),
    (54.385, 1.96, None),  # 20
    (61.745, 6.27, (1.58313, 59.4)),
    (-38.905, 1.91, None),
    (47.66, 8.2, (1.497, 81.5)),
    (-37.336, 1.72, None),
    (-139.574, 1.88, (1.58313, 59.4)),  # 25
    (29.777, 6.85, None),
    (-88.136, 4.55, (1.72165, 44.2)),
    (-28.483, 1.98, (1.49652, 82)),
    (81.833, 16.86, None),
    (-67.083, 1.99, (1.59885, 67.4)),  # 30
    (271.152, 0.18, None),
    (37.993, 5.43, (1.49939, 76.3)),
    (112.075, 27.03, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (0.0, -3.48002e-06, -6.5624e-09, 4.08341e-11, -5.5583e-14),
    22: (0.0, 6.17521e-06, -4.89932e-09, 1.54432e-11, -9.57953e-15),
    23: (0.0, 2.09252e-06, -6.35516e-10, 1.32715e-12, 2.01394e-15),
    24: (0.0, 5.96878e-06, -2.65107e-09, 7.36761e-12, -3.82552e-15),
    25: (0.0, 1.9606e-05, -7.08573e-08, 1.51309e-10, -1.46756e-13),
    26: (0.0, 1.78945e-05, -5.37049e-08, 7.12464e-11, 7.47341e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12554178B2/example-1")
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
