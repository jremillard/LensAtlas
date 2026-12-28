"""US9001440B2/table-21: camera lens, 10 elements, 92.28 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 92.28 / 2.9
HALF_FIELD = 20.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (863.309, 2.5, (1.7725, 49.6)),  # 1
    (46.45, 18.57, None),
    (56.361, 9.79, (1.83481, 42.7)),
    (-308.43, 14.33, None),
    (149.477, 13.07, (1.59282, 68.6)),  # 5
    (-33.606, 2.0, (1.58144, 40.9)),
    (633.069, 4.0, None),
    (INF, 7.64, None),  # 8: stop
    (-32.938, 2.0, (1.68893, 31.2)),
    (181.952, 9.23, (1.497, 81.6)),  # 10
    (-44.594, 0.2, None),
    (154.466, 5.55, (1.8061, 40.7)),
    (-79.48, 4.999, None),
    (-1374.147, 2.0, (1.48749, 70.4)),
    (56.337, 9.48, None),  # 15
    (-101.426, 4.39, (1.834, 37.3)),
    (-58.472, 10.25, None),
    (-45.671, 2.0, (1.7725, 49.6)),
    (-60.467, 60.002544, None),
]

ASPHERES = {  # surface: K, A4, A6
    13: (0.0, 1.135e-06, 1.385e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9001440B2/table-21")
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
