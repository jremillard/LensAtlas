"""US12800889B2/example-4: camera lens, 13 elements, 87.5 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 87.5 / 1.86
HALF_FIELD = 21.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (47.389, 6.93, (1.84666, 23.8)),  # 1
    (168.915, 0.2, None),
    (46.629, 7.713, (1.59319, 67.9)),
    (20954.696, 2.0, (1.84666, 23.8)),
    (30.529, 2.967, None),  # 5
    (40.993, 5.299, (1.59319, 67.9)),
    (183.696, 2.689, None),
    (389.304, 3.072, (1.945944, 18)),
    (-93.28, 1.1, (1.85, 27)),
    (60.942, 13.153, None),  # 10
    (INF, 4.613, None),  # 11: stop
    (-40.799, 1.1, (1.72, 43.6)),
    (6130.299, 0.2, None),
    (65.875, 6.929, (1.6968, 55.5)),
    (-87.261, 7.752, None),  # 15
    (234.1, 7.362, (1.7725, 49.6)),
    (-40.329, 1.1, (1.84666, 23.8)),
    (-61.665, 16.898, None),
    (-723.265, 4.425, (1.84666, 23.8)),
    (-61.965, 1.6, (1.48749, 70.3)),  # 20
    (82.427, 7.649, None),
    (-40.118, 1.6, (1.834, 37.2)),
    (-116.183, 9.10779, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -4.01821e-06, 3.20252e-10, -3.12345e-12, 3.14559e-15),
    21: (0.0, -2.97715e-06, -3.92189e-09, 1.7948e-12, -9.46067e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12800889B2/example-4")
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
