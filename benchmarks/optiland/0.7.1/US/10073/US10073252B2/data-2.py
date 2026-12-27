"""US10073252B2/data-2: wide-angle lens, 6 elements, 2.38 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.38 / 2.88
HALF_FIELD = 74.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.671, 0.6, (1.79136, 47)),  # 1
    (3.509, 1.35, None),
    (7.325, 0.5, (1.72422, 54.4)),
    (2.16, 1.88, None),
    (9.072, 1.13, (1.84712, 23.8)),  # 5
    (-41.834, 0.12, None),
    (INF, 2.2, None),  # 7: stop
    (7.626, 2.05, (1.61881, 63.9)),
    (-4.32, 0.1, None),
    (8.497, 0.45, (1.95906, 17.5)),  # 10
    (3.894, 2.23, (1.48749, 70.2)),
    (-20.651, 4.31, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, -4.28468e-03, 3.475e-04, -4.70858e-04),
    8: (0.0, -1.56532e-03, 3.10629e-04, 0.0),
    9: (0.0, 3.33603e-03, 9.66173e-05, 2.93916e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10073252B2/data-2")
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
