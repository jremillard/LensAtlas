"""US10120172B2/data-3: camera lens, 10 elements, 48 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 48 / 3.6
HALF_FIELD = 15.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (26.25, 2.6, (1.85478, 24.8)),  # 1
    (50.631, 0.2, None),
    (43.293, 0.8, (1.53775, 74.7)),
    (11.424, 8.1, None),
    (-186.996, 2.34, (1.7725, 49.6)),  # 5
    (-38.655, 5.77, None),
    (-14.98, 0.8, (1.78472, 25.7)),
    (554.539, 4.68, (1.6968, 55.5)),
    (-19.196, 0.15, None),
    (55.068, 5.0, (1.58313, 59.4)),  # 10
    (-18.319, 0.5, None),
    (INF, 1.84, None),  # 12: stop
    (-161.193, 1.63, (1.95906, 17.5)),
    (-49.264, 0.6, (1.6134, 44.3)),
    (19.274, 12.0, None),  # 15
    (INF, 17.48, None),
    (-123.248, 5.08, (1.62299, 58.2)),
    (-23.813, 1.3, (1.85478, 24.8)),
    (-29.552, 38.53, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -9.9772e-06, 4.05621e-09, 0.0, 0.0),
    11: (0.0, 1.86618e-05, 1.60228e-08, 3.81452e-11, 1.61469e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10120172B2/data-3")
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
