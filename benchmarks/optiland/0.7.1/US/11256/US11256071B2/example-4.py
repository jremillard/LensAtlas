"""US11256071B2/example-4: camera lens, 15 elements, 51.5 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 51.5 / 1.24
HALF_FIELD = 22.79

ROWS = [  # radius, thickness, (index, Abbe number)
    (82.892, 12.42, (1.76802, 49.2)),  # 1
    (-55.277, 1.0, (1.738, 32.3)),
    (76.505, 2.38, None),
    (41.265, 5.51, (1.95375, 32.3)),
    (419.045, 0.67, None),  # 5
    (85.376, 1.0, (1.65412, 39.7)),
    (23.769, 6.53, None),
    (-86440.894, 1.0, (1.66565, 35.6)),
    (30.477, 9.98, (2.001, 29.1)),
    (97.639, 3.47, None),  # 10
    (INF, 3.09, None),  # 11: stop
    (810.446, 9.76, (1.43875, 94.7)),
    (-23.577, 1.67, (1.72047, 34.7)),
    (246.328, 0.35, None),
    (57.202, 10.09, (1.76385, 48.5)),  # 15
    (-30.594, 0.99, (1.66565, 35.6)),
    (56.589, 1.73, None),
    (71.756, 6.81, (1.854, 40.4)),
    (-47.378, 0.06, None),
    (53.489, 9.22, (1.883, 40.8)),  # 20
    (-44.512, 1.98, (1.66565, 35.6)),
    (34.871, 9.28, None),
    (-40.641, 1.96, (1.6134, 44.3)),
    (-2480.291, 2.96, (1.854, 40.4)),
    (-154.75, 9.96, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -1.25274e-06, -4.1495e-10, 9.58468e-14, 2.22678e-17, 0.0),
    18: (0.0, -2.25923e-06, 8.73754e-10, -3.92386e-12, -8.48899e-18, 0.0),
    19: (0.0, 1.43503e-06, 8.01071e-10, -1.43275e-12, 0.0, 0.0),
    25: (0.0, 2.90301e-06, 2.73324e-10, 1.09277e-11, -1.31337e-14, 5.68359e-18),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11256071B2/example-4")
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
