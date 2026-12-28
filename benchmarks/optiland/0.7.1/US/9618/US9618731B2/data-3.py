"""US9618731B2/data-3: wide-angle lens, 6 elements, 2.57 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 2.57 / 2.88
HALF_FIELD = 50.92

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.295, 0.6, (1.83481, 42.7)),  # 1
    (3.377, 1.19, None),
    (4.947, 0.64, (1.95906, 17.5)),
    (4.947, 0.45, (1.54701, 46.2)),
    (1.941, 2.01, None),  # 5
    (INF, 1.03, None),  # 6: stop
    (8.696, 3.74, (1.8208, 42.7)),
    (-3.464, 0.12, None),
    (82.587, 2.14, (1.741, 52.6)),
    (-3.814, 0.49, (2.1042, 17)),  # 10
    (-15.73, 2.93, None),
    (INF, 0.2, (1.51633, 64.1)),
    (INF, 1.01, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -1.88086e-03, 1.29962e-04, -1.33757e-05, 0.0),
    7: (0.0, -2.70061e-03, 3.58514e-04, 0.0, 0.0),
    8: (0.0, 3.42379e-03, 2.1641e-04, -1.74455e-05, 3.44742e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9618731B2/data-3")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
