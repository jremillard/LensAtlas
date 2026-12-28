"""US9001440B2/table-5: camera lens, 10 elements, 57.3 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 57.3 / 2.9
HALF_FIELD = 21.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (-617.864, 1.3, (1.72, 46)),  # 1
    (27.595, 2.81, None),
    (27.544, 6.02, (1.7725, 49.6)),
    (-90.28, 0.23, None),
    (25.506, 3.9, (1.8042, 46.5)),  # 5
    (77.524, 0.8, None),
    (1665.406, 1.2, (1.54072, 47.2)),
    (19.968, 3.4, None),
    (INF, 3.0, None),  # 9: stop
    (-24.803, 1.2, (1.56732, 42.8)),  # 10
    (22.251, 4.33, (1.497, 81.6)),
    (-170.272, 0.2, None),
    (43.161, 4.59, (1.55332, 71.7)),
    (-29.414, 3.02, None),
    (-210.171, 1.2, (1.55332, 71.7)),  # 15
    (34.532, 5.92, None),
    (67.511, 5.06, (1.8042, 46.5)),
    (-48.991, 0.85, None),
    (-42.109, 1.2, (1.69895, 30)),
    (-142.815, 39.812348, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 1.311e-05, 2.122e-08),
    15: (0.0, 2.714e-06, 1.18e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9001440B2/table-5")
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
