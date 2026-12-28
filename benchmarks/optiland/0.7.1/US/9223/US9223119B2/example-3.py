"""US9223119B2/example-3: camera lens, 9 elements, 18.21 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 18.21 / 3.6
HALF_FIELD = 36.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (32.413, 1.3, (1.72, 50.2)),  # 1
    (14.451, 7.36, None),
    (-170.774, 1.0, (1.72, 50.2)),
    (38.022, 0.1, None),
    (21.514, 2.27, (1.92286, 18.9)),  # 5
    (31.158, 32.36, None),
    (30.945, 2.67, (1.7433, 49.3)),
    (1744.885, 2.8, None),
    (19.076, 0.8, (1.84666, 23.9)),
    (11.515, 4.1, (1.60311, 60.6)),  # 10
    (-51.101, 1.8, None),
    (INF, 2.03, None),  # 12: stop
    (-99.968, 1.8, (1.6779, 54.9)),
    (21.571, 13.76, None),
    (-47.215, 1.2, (1.58306, 30.2)),  # 15
    (-46.684, 0.27, None),
    (21.961, 2.4, (1.58267, 46.4)),
    (50.717, 18.21, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -8.20445e-06, -4.85557e-08, 1.1874e-10, 0.0),
    13: (0.0, -3.29655e-06, 3.35387e-07, -7.73602e-10, 0.0),
    16: (0.0, 3.39745e-05, 2.25152e-07, -1.22872e-09, 7.03392e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9223119B2/example-3")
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
