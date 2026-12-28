"""US10866390B2/table-2: camera lens, 13 elements, 83 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 83 / 1.24
HALF_FIELD = 14.61

ROWS = [  # radius, thickness, (index, Abbe number)
    (86.121, 5.53, (1.6968, 55.5)),  # 1
    (121.753, 0.3, None),
    (49.386, 12.6, (1.497, 81.5)),
    (109.809, 0.3, None),
    (39.228, 13.13, (1.497, 81.5)),  # 5
    (219.136, 0.5, None),
    (71.446, 2.5, (1.72047, 34.7)),
    (26.788, 16.94, None),
    (INF, 9.33, None),  # 9: stop
    (-66.103, 1.6, (1.66565, 35.6)),  # 10
    (41.594, 1.0, (1.60401, 24.2)),
    (53.417, 10.3, (1.83481, 42.7)),
    (-52.889, 1.22, None),
    (-39.176, 1.6, (1.5927, 35.3)),
    (77.248, 9.71, (1.90043, 37.4)),  # 15
    (-66.143, 1.5, None),
    (128.257, 9.81, (1.804, 46.5)),
    (-33.289, 2.0, (1.6727, 32.1)),
    (-162.603, 0.36, None),
    (-484.864, 2.0, (1.48749, 70.2)),  # 20
    (130.368, 5.08, None),
    (-45.257, 3.0, (1.90043, 37.4)),
    (-166.614, 13.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -1.91492e-06, -2.80846e-10, 1.97914e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10866390B2/table-2")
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
