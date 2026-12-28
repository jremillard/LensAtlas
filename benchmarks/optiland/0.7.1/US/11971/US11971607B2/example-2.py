"""US11971607B2/example-2: camera lens, 16 elements, 34 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 34 / 1.45
HALF_FIELD = 32.47

ROWS = [  # radius, thickness, (index, Abbe number)
    (305.56, 2.6, (1.58313, 59.4)),  # 1
    (26.693, 7.22, None),
    (111.981, 2.78, (2.001, 29.1)),
    (1598.387, 6.26, None),
    (-41.621, 1.7, (1.54072, 47.2)),  # 5
    (309.463, 0.77, None),
    (56.088, 10.76, (1.76385, 48.5)),
    (-43.941, 1.7, (1.85478, 24.8)),
    (-76.336, 7.05, None),
    (53.699, 2.92, (1.76385, 48.5)),  # 10
    (184.069, 0.15, None),
    (27.287, 3.94, (1.91082, 35.3)),
    (56.989, 1.4, (1.738, 32.3)),
    (19.071, 9.3, None),
    (INF, 4.96, None),  # 15: stop
    (-25.785, 6.78, (1.497, 81.5)),
    (-15.125, 1.2, (1.72047, 34.7)),
    (-56.302, 0.2, None),
    (67.909, 10.53, (1.43875, 94.7)),
    (-28.975, 0.2, None),  # 20
    (299.811, 5.45, (1.85135, 40.1)),
    (-55.256, 1.2, None),
    (48.414, 6.49, (1.95375, 32.3)),
    (-211.5, 1.7, (1.738, 32.3)),
    (25.843, 6.03, None),  # 25
    (191.537, 8.12, (1.497, 81.5)),
    (-35.708, 1.6, (1.6134, 44.3)),
    (341.25, 12.96, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -2.71577e-06, -2.69024e-09, -2.3874e-12, -1.21757e-16, -1.60572e-19),
    21: (0.0, -6.07205e-06, 1.22182e-11, -5.33869e-12, 6.11074e-15, -1.22548e-17),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11971607B2/example-2")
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
