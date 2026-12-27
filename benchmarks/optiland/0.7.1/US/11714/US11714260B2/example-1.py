"""US11714260B2/example-1: camera lens, 10 elements, 28.6 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 28.6 / 1.85
HALF_FIELD = 37.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (166.725, 1.5, (1.51633, 64.1)),  # 1
    (17.847, 13.73, None),
    (30.903, 3.94, (1.90043, 37.4)),
    (-170.378, 3.36, None),
    (-200.954, 4.0, (1.91082, 35.3)),  # 5
    (-21.588, 1.0, (1.72825, 28.5)),
    (90.491, 2.02, None),
    (INF, 3.27, None),  # 8: stop
    (70.847, 1.74, (1.804, 46.5)),
    (-300.114, 3.64, None),  # 10
    (-18.714, 1.0, (1.85478, 24.8)),
    (38.885, 5.54, (1.497, 81.5)),
    (-28.697, 0.15, None),
    (248.946, 4.85, (1.95375, 32.3)),
    (-29.607, 4.37, None),  # 15
    (-66.159, 2.2, (1.72916, 54.7)),
    (-40.851, 10.0, None),
    (-23.83, 1.5, (1.51742, 52.4)),
    (-45.53, 13.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (0.0, 1.51499e-05, -1.89505e-08, 4.59451e-10, -1.29807e-12, -2.87757e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11714260B2/example-1")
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
